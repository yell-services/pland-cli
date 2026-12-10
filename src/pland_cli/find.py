"""pland find: keyword search over every generated and enriched command."""
from __future__ import annotations

import re
import sys
from dataclasses import asdict, dataclass, field

import click

from pland_cli._codegen.extract import extract_operations
from pland_cli._codegen.groups import GROUP_ALIASES, GROUP_HELP
from pland_cli._codegen.security import risk_of
from pland_cli._codegen.spec import load_spec
from pland_cli.utils import output as out_mod

# German domain words and verbs (normalized: lowercase, umlauts folded, no
# separators) -> the English tokens the API, the command names and the summaries
# use. A key also covers words it starts with (Rechnungen, Lohnabrechnung); the
# longest such key wins, and it stays a search term itself (Stornorechnung: storno).
SYNONYMS: dict[str, list[str]] = {
    "lohn": ["salary", "salaries", "wage", "payroll"],
    "lohndaten": ["contract", "version", "payroll"],
    "urlaub": ["vacation", "leave", "absence"],
    "urlaubskonto": ["leave", "vacation", "account"],
    "rechnung": ["invoice"],
    "gutschrift": ["credit"],
    "mahnung": ["reminder"],
    "storno": ["cancel"],
    "stornieren": ["cancel", "storno"],
    "angebot": ["offer"],
    "objekt": ["object"],
    "kundenobjekt": ["customer", "object"],  # not kunde: Kundenobjekte are objects
    "mitarbeiter": ["user", "employee"],
    "einsatz": ["job"],
    "tour": ["wrapper", "wrappers"],
    "zeiterfassung": ["time", "tracking", "timetracking"],
    "stundenzettel": ["timesheet", "time", "tracking", "timetracking"],
    "abwesenheit": ["absence"],
    "formular": ["form"],
    "nummernkreis": ["number", "range"],
    "lastschrift": ["direct", "debit", "mandate"],
    "erechnung": ["einvoice", "xrechnung", "zugferd"],
    "kunde": ["customer"],
    "auftrag": ["assignment"],
    "zuschlag": ["surcharge"],
    # compounds the prefix rule misses or sends elsewhere
    "arbeitszeit": ["time", "tracking", "timetracking"],
    "krank": ["sick", "absence"],
    "krankmeldung": ["sick", "absence"],
    "krankheit": ["sick", "absence"],
    # health insurance, not sick leave: longer keys without synonyms beat krank
    "krankenkasse": [],
    "krankenversicherung": [],
    "stundenlohn": ["hourly", "wage"],
    "rechnungsnummer": ["invoice", "number"],
    "kundenportal": ["client", "portal"],
    # verbs -> the action words of command names
    "senden": ["send"],
    "versenden": ["send"],
    "annehmen": ["accept"],
    "ablehnen": ["decline", "reject"],
    "genehmigen": ["approve"],
    "freigeben": ["release", "approve"],
    "anlegen": ["create"],
    "erstellen": ["create"],
    "loeschen": ["delete"],
    "aendern": ["update"],
    "bearbeiten": ["update"],
    "herunterladen": ["download"],
    "hochladen": ["upload"],
    "archivieren": ["archive"],
    "beantragen": ["request", "create"],
}

_UMLAUTS = str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"})
_CAMEL = re.compile(r"(?<=[a-z0-9])(?=[A-Z])")
_NON_WORD = re.compile(r"[^a-z0-9]+")
_MIN_PREFIX = 3  # shorter terms ("e" of e-rechnung) match whole tokens only
_RISK_RANK = {"free": 0, "confirm": 1, "varies": 1, "critical": 2}


@dataclass
class Entry:
    group: str
    command: str
    summary: str
    method: str
    path: str
    risk: str
    source: str
    # description, parameter names, group help and aliases: weight 1, never printed
    keywords: str = field(default="", repr=False)


def _words(text: str) -> list[str]:
    return [w for w in _NON_WORD.split(text.lower().translate(_UMLAUTS)) if w]


def normalize(text: str) -> list[str]:
    """Lowercase tokens, umlauts folded, split on camelCase, -, /, _ and whitespace."""
    return _words(_CAMEL.sub(" ", text))


def _tokens(text: str) -> set[str]:
    # whole words too, so XRechnung, ZUGFeRD and eInvoiceConfigs also match unsplit
    return set(normalize(text)) | set(_words(text))


def _synonyms(term: str) -> list[str]:
    """The longest key the term is or starts with (4+ chars for a prefix), with its synonyms.

    An exact key is always the longest. The key is returned too: the compound
    Stornorechnung must still match storno in names and paths, not only cancel.
    """
    keys = [k for k in SYNONYMS if k == term or (len(k) >= 4 and term.startswith(k))]
    if not keys:
        return []
    key = max(keys, key=len)
    return [key, *SYNONYMS[key]]


def _terms(word: str) -> set[str]:
    parts = normalize(word)
    terms = {*parts, "".join(parts)}
    for term in list(terms):
        terms.update(_synonyms(term))
    return terms - {""}


def _matches(term: str, tokens: set[str]) -> bool:
    if term in tokens:
        return True
    return len(term) >= _MIN_PREFIX and any(t.startswith(term) for t in tokens)


def search(entries: list[Entry], words: list[str], limit: int = 15) -> list[Entry]:
    """Entries ranked by matched terms: name 3, summary 2, path and keywords 1 each.

    Ties go by group; inside a group to reads, then the lower risk, so a write
    never outranks an equal read of the same thing (Lohndaten); then to list
    commands (a bare noun such as Kunden cannot tell list from count or
    delete), then command. Group first keeps a verb query on its target:
    Rechnung stornieren must not bury invoice set-canceled under every equal
    read of the invoice-storno group. Enriched commands have no method and
    count as reads: all but batch run only read.
    """
    terms: set[str] = set().union(*(_terms(w) for w in words))
    scored = []
    for e in entries:
        fields = ((3, _tokens(f"{e.group} {e.command}")), (2, _tokens(e.summary)),
                  (1, _tokens(f"{e.path} {e.keywords}")))
        score = sum(w for t in terms for w, toks in fields if _matches(t, toks))
        if score:
            scored.append((-score, e.group, e.method not in ("get", ""),
                           _RISK_RANK.get(e.risk, 1), not e.command.startswith("list"),
                           e.command, e))
    scored.sort(key=lambda s: s[:6])
    return [s[6] for s in scored[:limit]]


def _group_keywords() -> dict[str, str]:
    aliases: dict[str, list[str]] = {}
    for alias, group in GROUP_ALIASES.items():
        aliases.setdefault(group, []).append(alias)
    return {g: " ".join([help_, *aliases.get(g, [])]) for g, help_ in GROUP_HELP.items()}


def build_entries(root: click.Group) -> list[Entry]:
    """Every operation of the spec, then the enriched commands of the Click tree."""
    from pland_cli.enrichment.registry import OVERRIDES

    group_kw = _group_keywords()
    entries = []
    for op in extract_operations(load_spec()):
        params = " ".join(p["name"] for p in op.path_params + op.query_params)
        entries.append(Entry(
            op.group, op.command, op.summary, op.method, op.path,
            risk_of(op.method, op.path, op.tag), op.source,
            f"{op.description} {params} {group_kw.get(op.group, '')}",
        ))
    for group, command, _new in OVERRIDES:
        grp = root.commands.get(group)
        cmd = grp.commands.get(command) if isinstance(grp, click.Group) else None
        if cmd is None:
            continue
        summary, _, rest = (cmd.help or "").strip().partition("\n")
        options = " ".join(p.name or "" for p in cmd.params if not getattr(p, "hidden", False))
        entries.append(Entry(group, command, summary, "", "", enriched_risk(cmd), "enriched",
                             f"{rest} {options} {group_kw.get(group, '')}"))
    return entries


def enriched_risk(cmd: click.Command) -> str:
    """Enriched commands gate nothing themselves, except batch run, which gates by its file."""
    return "varies" if any("--confirm" in p.opts for p in cmd.params) else "free"


def format_line(e: Entry) -> str:
    return f"pland {e.group} {e.command} — {e.summary} [{e.risk}] ({e.source})"


@click.command("find")
@click.argument("WORDS", nargs=-1, required=True)
@click.pass_context
def find_cmd(ctx: click.Context, words: tuple[str, ...]) -> None:
    """Find commands by keyword, German domain words included (Lohn, Rechnung, Urlaub)."""
    from pland_cli.cli import main as _root

    out_mod.set_json(ctx.obj.get("as_json", False))
    hits = search(build_entries(_root), list(words))
    if not hits:
        print("No command matches. Try other words, or see the groups with pland --help.",
              file=sys.stderr)
    if out_mod.USE_JSON or out_mod.FIELDS:
        out_mod.out([{k: v for k, v in asdict(e).items() if k != "keywords"} for e in hits])
    else:
        for e in hits:
            click.echo(format_line(e))
