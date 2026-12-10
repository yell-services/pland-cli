# Route discovery

Tools that compare the pland API against what this CLI knows. Everything here talks to the
live API with GET and the non-existent method `PROBE` only, and never prints or stores a
response body: only status codes, `errors[].message` and, for a 2xx, the JSON type.
`out/` is gitignored; nothing in it is ever committed.

## Dead operations: `probe.py`

```sh
uv run python -I scripts/discover/probe.py dead
```

Prints every operation of the spec (`load_spec()`) that the live router does not serve.

## Routes the dashboard uses: `extract.mjs` + `build_candidates.py`

1. Install the JS parser into its own temp directory (scripts disabled):

   ```sh
   TOOLS=$(mktemp -d) && npm i --prefix "$TOOLS" --ignore-scripts --no-audit --no-fund acorn@8 acorn-walk@8
   ```

2. Extract the routes:

   ```sh
   node scripts/discover/extract.mjs "$TOOLS"
   ```

   It downloads `https://cloud.pland.app/` (index.html and every chunk it references,
   recursively) into a fresh temp directory and parses the bundles with acorn. The bundles are
   never executed. It writes `out/routes.json`: one entry per method + path with the query
   parameter and body field names visible at the call site, the frontend service and method,
   and nearby UI strings (`context`). To parse bundles you already have, pass their directory
   as a second argument. With `DISCOVER_UNRESOLVED=1` it also lists the request calls whose
   URL it could not work out.

3. Subtract the known spec and probe the rest live:

   ```sh
   uv run python -I scripts/discover/build_candidates.py
   ```

   This drops every route `load_spec()` already has and gives each path one set of placeholder
   names. It then probes the rest:

   - A real GET, with dummy ids, only goes to a read whose frontend method starts with a read
     verb (`getX`, `loadX`, `countX`, …) and whose path has no action-like segment.
   - Every other route only gets `PROBE`. It stays a candidate only if the method the dashboard
     uses is in the allowed list.
   - A GET answer of "Failed to parse Id: <segment>", where the segment is one of the path's own
     literal segments, means a `/{id}` route caught the request: the route is dropped.
   - A GET answer of "Method not allowed. …" is read like a PROBE answer.
   - "Not found.", an empty message, 401/403 and 5xx are re-checked with `PROBE`.
   - A route kept by `PROBE` alone, whose last segment is literal and whose methods equal those
     of its `{id}` sibling, may be that `{id}` route: it stays a candidate, flagged unverified.

   It writes two files:

   - `out/candidates.yaml`: OpenAPI `paths` of the live routes, with `x-pland-frontend` and
     `x-pland-probe`.
   - `out/candidates.md`: the live and the dropped routes as tables.

   It exits 1 and prints the routes of `tests/fixtures/discovered_must_have.tsv` that are not
   live candidates. With `--no-probe` it only subtracts.

`openapi.discovered.yaml` is the reviewed result of `candidates.yaml`. Rerun both steps to see
what pland added or dropped since.
