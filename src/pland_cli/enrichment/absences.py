from __future__ import annotations

import click

from pland_cli.core.pagination import paginate
from pland_cli.enrichment.registry import enrich, get_client
from pland_cli.utils import output as out_mod
from pland_cli.utils.timestamps import end_of_day_ms, parse_date, to_ms


@enrich("absences", "in-range", new=True)
@click.command()
@click.option("--from", "frm", required=True, help="Start YYYY-MM-DD.")
@click.option("--to", "to", required=True, help="End YYYY-MM-DD.")
@click.option("--approved-only", is_flag=True, help="Only approved ones (approvedBy set).")
@click.pass_context
def absences_in_range(ctx: click.Context, frm: str, to: str, approved_only: bool) -> None:
    """Absences that overlap a date range, filtered client-side on dtStart and dtEnd.

    One without an end date counts for its first day only.
    """
    out_mod.set_json(ctx.obj.get("as_json", False))
    client = get_client(ctx)
    from_ms = to_ms(parse_date(frm))
    to_ms_end = end_of_day_ms(to)
    rows = [
        a for a in paginate(client, "/absences/", None)
        if a.get("dtStart") is not None
        and int(a["dtStart"]) <= to_ms_end
        and int(a.get("dtEnd") or a["dtStart"]) >= from_ms
    ]
    if approved_only:
        rows = [r for r in rows if r.get("approvedBy")]
    out_mod.out(rows)
