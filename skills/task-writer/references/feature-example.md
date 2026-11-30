# Feature example — Export filtered history to CSV

**Request.** “Save a task for an Export CSV button, then implement it so I
can download what I’m viewing.”

**Review.** The history page shows 20 records at a time. The writer asks,
“If June has 23 matching records and you click Export on page two, which
records should the file contain?” The requester replies, “All 23. I need
the whole month to reconcile it in a spreadsheet. Keep the order and columns
I see on screen, and keep the column headers even for an empty month.”

## Task saved before implementation

**Outcome and purpose.** Add **Export CSV** to the history page so a user can
reconcile a filtered period in a spreadsheet. Export every matching record
the signed-in user can see, in display order, from any page of the results.

**Inputs and decisions.** Start with the [history view and query](#history-view-and-query)
from this fictional application. The view displays Date, Partner, and Note.
The query determines which records the viewer may read. The 20-row limit
belongs to the screen.

**Approach.** Use the same access-scoped, filtered and sorted query for the
download. Apply pagination only when rendering the page. The executor can
choose the CSV library.

**Planned check.** Give the test account one visible entry per day from
June 1 through June 23, 2026. The June 22 note reads `Coffee, then a walk`.
Add a May 31 entry for this account and a June 24 entry visible only to a
different account.

- Filter to June, newest first, go to page two, and export. Parse the download
  with a CSV reader. Expect the header `Date,Partner,Note` and the same 23
  rows as the two history pages combined, ordered June 23 through June 1.
  The June 22 note must parse as one field. Check that both extra entries
  are absent.
- Filter to April and export. Expect the same header and zero data rows.

**Execution result at drafting.** Pending implementation and verification.

## Illustrative handoff after verification

> Exporting from page two initially returned only the last three entries.
> I moved the export to the query before pagination and repeated the June
> check. The CSV reader returned all 23 rows in the same order as the two
> pages. The June 22 note occupied one field, and both extra entries were
> absent. The April download contained just the header.

## History view and query

```python
def history_page(viewer, filters, sort, page):
    rows = history_visible_to(viewer).filter_by(filters).order_by(sort)
    return render_history(rows.page(page, size=20), columns=["Date", "Partner", "Note"])
```
