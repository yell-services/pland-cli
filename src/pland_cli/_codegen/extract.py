from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any

from pland_cli._codegen.naming import command_name, tag_to_group

_METHODS = ("get", "post", "put", "patch", "delete")
_NON_JSON = ("application/pdf", "application/zip", "application/xml",
             "application/octet-stream", "image/jpeg")
# Body fields the server sets, which the spec does not mark readOnly. The base
# schema Entity adds _id, number, companyId and status to every stored record.
_SERVER_SET = {"_id", "__v", "createdAt", "updatedAt", "createdBy", "updatedBy",
               "documentUrl", "failedAccessCount", "totals"}
_ENTITY = "#/components/schemas/Entity"


@dataclass
class Operation:
    operation_id: str
    tag: str
    method: str
    path: str
    group: str
    command: str
    summary: str
    description: str = ""
    path_params: list[dict] = field(default_factory=list)
    query_params: list[dict] = field(default_factory=list)
    has_json_body: bool = False
    is_multipart: bool = False
    returns_binary: bool = False
    source: str = "legacy"
    verified: str | None = None
    # (name, type, required) of the top-level JSON body fields
    body_fields: list[tuple[str, str, bool]] = field(default_factory=list)
    # components/schemas name of the JSON body, when it is a plain $ref to one
    body_schema: str | None = None
    # top-level keys of the 200/201 JSON body; for a list, those of one item
    response_fields: list[str] = field(default_factory=list)


def extract_operations(spec: dict) -> list[Operation]:
    ops: list[Operation] = []
    for path, methods in (spec.get("paths") or {}).items():
        for method, op in (methods or {}).items():
            if method not in _METHODS or not isinstance(op, dict):
                continue
            tag = (op.get("tags") or ["Untagged"])[0]
            group = tag_to_group(tag)
            opid = op.get("operationId", "")
            params = op.get("parameters", [])
            path_params = [p for p in params if p.get("in") == "path"]
            query_params = [_query_param(p, spec) for p in params if p.get("in") == "query"]
            content = (op.get("requestBody") or {}).get("content", {})
            resp_cts = {
                ct
                for r in (op.get("responses") or {}).values()
                for ct in (r.get("content") or {})
            }
            # YAML reads an unquoted 2026-12-10 as a date; keep the text form.
            verified = op.get("x-pland-verified")
            ops.append(
                Operation(
                    operation_id=opid,
                    tag=tag,
                    method=method,
                    path=path,
                    group=group,
                    command=command_name(opid, group, method, path),
                    summary=op.get("summary", "") or (op.get("description") or "")[:80],
                    description=op.get("description") or "",
                    path_params=path_params,
                    query_params=query_params,
                    has_json_body="application/json" in content,
                    is_multipart="multipart/form-data" in content,
                    returns_binary=any(ct in _NON_JSON for ct in resp_cts),
                    source=op.get("x-pland-source", "legacy"),
                    verified=None if verified is None else str(verified),
                    body_fields=_body_fields(content.get("application/json"), spec),
                    body_schema=_body_schema(content.get("application/json")),
                    response_fields=_response_fields(op.get("responses") or {}, spec),
                )
            )
    _disambiguate(ops)
    return ops


def _deref(schema: dict, spec: dict) -> dict:
    for _ in range(20):  # a self-referencing $ref must not loop forever
        ref = schema.get("$ref")
        if not isinstance(ref, str) or not ref.startswith("#/"):
            return schema
        node: Any = spec
        for key in ref[2:].split("/"):
            node = node.get(key) if isinstance(node, dict) else None
        if not isinstance(node, dict):
            return {}
        schema = node
    return schema


def _query_param(param: dict, spec: dict) -> dict:
    """The parameter with a ``$ref`` schema resolved and flagged ``from_ref``.

    Filters such as from/dtStartTo point to an integer timestamp schema via $ref.
    """
    schema = param.get("schema") or {}
    if "$ref" not in schema:
        return param
    return {**param, "schema": _deref(schema, spec), "from_ref": True}


def _merged(schema: dict, spec: dict, depth: int = 0,
            skip: str | None = None) -> tuple[dict, list[str]]:
    """Properties and required names of a schema, with ``$ref`` followed and ``allOf`` merged.

    An ``allOf`` part that is a ``$ref`` to ``skip`` is left out.
    """
    schema = _deref(schema, spec)
    props: dict = {}
    required: list[str] = []
    if depth < 20:
        for part in schema.get("allOf") or []:
            if skip and part.get("$ref") == skip:
                continue
            p, r = _merged(part, spec, depth + 1, skip)
            props.update(p)
            required += r
    props.update(schema.get("properties") or {})
    required += schema.get("required") or []
    return props, required


def _type_name(schema: dict) -> str:
    if isinstance(schema.get("$ref"), str):
        return schema["$ref"].rsplit("/", 1)[-1]
    if "type" in schema:
        return str(schema["type"])
    if "allOf" in schema or "properties" in schema:
        return "object"
    variants = schema.get("oneOf") or schema.get("anyOf") or []
    return "|".join(_type_name(v) for v in variants) or "any"


def _body_fields(media: dict | None, spec: dict) -> list[tuple[str, str, bool]]:
    """Top-level fields an agent sends, without the ones the server sets."""
    schema = _deref((media or {}).get("schema") or {}, spec)
    props, required = _merged(schema, spec, skip=_ENTITY)
    # a oneOf body: the union of its variants, required where every variant requires it
    variants = [_merged(v, spec, skip=_ENTITY) for v in schema.get("oneOf") or schema.get("anyOf") or []]
    for p, _ in variants:
        for name, s in p.items():
            props.setdefault(name, s)
    if variants:
        required += [n for n in variants[0][1] if all(n in r for _, r in variants)]
    for name in required:  # required but undocumented: an agent still has to send it
        props.setdefault(name, {})
    return [(name, _type_name(s if isinstance(s, dict) else {}), name in required)
            for name, s in props.items()
            if name not in _SERVER_SET and not (isinstance(s, dict) and s.get("readOnly"))]


def _response_fields(responses: dict, spec: dict) -> list[str]:
    resp = _deref(responses.get("200") or responses.get("201") or {}, spec)
    schema = _deref(((resp.get("content") or {}).get("application/json") or {}).get("schema") or {},
                    spec)
    if schema.get("type") == "array":
        schema = schema.get("items") or {}
    return list(_merged(schema, spec)[0])


def _body_schema(media: dict | None) -> str | None:
    ref = ((media or {}).get("schema") or {}).get("$ref")
    prefix = "#/components/schemas/"
    return ref[len(prefix):] if isinstance(ref, str) and ref.startswith(prefix) else None


def _disambiguate(ops: list[Operation]) -> None:
    """Resolve ``(group, command)`` collisions deterministically, in place.

    Item- vs. collection-endpoints (differing only by an ``{id}`` path param)
    otherwise collapse onto the same command name, which would hard-fail the
    generator. The naming rule itself stays untouched; collisions are resolved
    here as a post-processing step.
    """
    by_key: dict[tuple[str, str], list[Operation]] = defaultdict(list)
    for op in ops:
        by_key[(op.group, op.command)].append(op)

    for group_ops in by_key.values():
        if len(group_ops) < 2:
            continue
        # First (fewest path params, i.e. usually the collection endpoint) keeps
        # its name; every further op gets a "-by-<last-path-param>" suffix.
        group_ops.sort(key=lambda o: (len(o.path_params), o.path))
        used = {group_ops[0].command}
        for op in group_ops[1:]:
            suffix = op.path_params[-1]["name"] if op.path_params else "x"
            candidate = f"{op.command}-by-{suffix}"
            # If that still collides (multiple ops share the same last param),
            # append a numeric suffix until unique.
            unique = candidate
            n = 2
            while unique in used:
                unique = f"{candidate}-{n}"
                n += 1
            op.command = unique
            used.add(unique)
