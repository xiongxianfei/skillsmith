**Conclusion shown in chat before the brief**

> You clarified that reconciliation covers the whole filtered month. That
> rules out the earlier idea of exporting just the current page. I recommend
> reusing the history query before pagination so the file respects the same
> filters, sort order and access rules. This can produce larger downloads.
> XLSX came up as a suggestion. I recommend keeping this task to CSV.

# Export filtered history to CSV

## Motivation

The history page shows 20 records at a time. The requester asked for a button
to “download what I’m viewing.” When asked what should happen on page two,
they explained that they reconcile a full month in a spreadsheet.

## Inputs

Use the existing history view and its query in this fictional application.
The signed-in user may export only the records they can read.

### History view and query

```python
def history_page(viewer, filters, sort, page):
    rows = history_visible_to(viewer).filter_by(filters).order_by(sort)
    return render_history(rows.page(page, size=20), columns=["Date", "Partner", "Note"])
```

## Output

Add **Export CSV** to the history page so the requester can download the full
filtered period. If 23 records match and the user clicks Export on page two,
the file must contain all 23 matching rows in display order. Keep the screen’s
Date, Partner, and Note columns, including the headers when no records match.

## Approach

Use the same access-scoped, filtered and sorted query for the download.
Apply pagination only when rendering the page. The executor can choose the
CSV library.

## Verification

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

**Review in chat.** Do you approve this recommendation and task for execution?

### Illustrative handoff after verification

After reviewing the brief in chat, the requester approved execution. The executor
saved the approved brief as `tasks/001-20260630-export-history.md` in the example
project before editing the application. After running the checks, they added
their findings to the same file.

> The first June export returned only the last three entries. I moved the export
> to the query before pagination and repeated the check from page two. The CSV
> reader returned all 23 rows in display order. The June 22 note occupied one
> field, and both extra entries were absent. The April download contained just
> the header.
