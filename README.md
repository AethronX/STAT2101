# STAT 2101 · Study materials (SQU)

## Open this one file: `Final-Review/STAT2101-FINAL-BOOK.pdf`

The whole course for the final (Tue 29/12/2026, 8:00–11:00) in one PDF, ordered Chapter 1 → 10, with:
- an hour-by-hour 4-day plan (Fri 25 → Mon 28) and the exam-morning routine,
- a contents table with book pages, study time and day for every item,
- each chapter opened by its mind map with a banner showing its day and time,
- the Mixed Drill, Mock A and Mock B, then their answers, the final-night sheets and the z, t and binomial tables,
- bookmarks for every chapter and file. No R or lab material.

New chapters as single files: `Chapter6/STAT2101-Ch6-COMPLETE.pdf`, `Chapter8/STAT2101-Ch8-COMPLETE.pdf`, `Chapter10/STAT2101-Ch10-COMPLETE.pdf`.

Everything else in the chapter folders is the source material the book was assembled from; you do not need to open it.

| Folder | Contents |
|---|---|
| `Final-Review/` | **Final Book**, master sheet, formula map, probability playbook, Ch 6–7–8 guide, mind maps, mocks, drill, Table B |
| `Chapter1/` … `Chapter10/` | Per-chapter lessons, revision packs, questions, answers, sheets (sources) |
| `common/` | Shared builders, PDF renderers, `strip_r.py` (removes R/lab content from generated HTML) |

Rebuild the book: `python3 Final-Review/src/book/buildbook.py` (contents, times and plan live in `Final-Review/src/book/plan.py`).
