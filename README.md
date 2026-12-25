# STAT 2101 · Study materials (SQU)

## Open the folder `A-Plus-Plan/`: 7 files + the plan

Final exam: Tue 29/12/2026, 8:00–11:00.

| # | File | Contents |
|---|---|---|
| 00 | Plan (read first) | One-page study tracker (tick box per block + express path), hour-by-hour schedule Fri 25 night → Mon 28, contents |
| 01 | Chapter 10 | Correlation and regression |
| 02 | Chapters 6 · 7 · 8 | + the decision guide that links them |
| 03 | Chapters 4 · 5 | + the Probability Playbook that links them |
| 04 | Chapters 1 · 2 · 3 | |
| 05 | Review | Mind maps, Master Sheet, Formula Map, A+ tips |
| 06 | Exams | Mock A, Mock B, Mixed Drill + z, t and binomial tables |
| 07 | Answers | Mock A, Mock B, Mixed Drill |

Every file opens with a designed cover (contents, pages, time, day); every chapter opens with a divider page (its four steps with pages and tick boxes), then **mind map → full lessons → summary of rules → practice questions with answers**. No R or lab material.

All study pages use one easy-on-the-eyes theme: warm paper background, soft contrast, Fraunces / Inter / Tajawal fonts, rounded cards (`common/theme.css`, rendered by `common/restyle.py`).

All of it in one file: `Final-Review/STAT2101-FINAL-BOOK.pdf` (bookmarked, plan in front).

Rebuild: `cd Final-Review/src/book && python3 tips.py && python3 buildbook.py` (grouping, times and plan in `plan.py`, covers in `design.py`).
