# STAT 2101 · Final exam review (29/12/2026)

**Open `STAT2101-FINAL-BOOK.pdf`.** It is the complete course in one file (Ch 1 → 10, each as mind map → full lessons → summary of rules → questions with answers; then mocks, answers, whole-course sheets, tables) with the hour-by-hour 4-day plan and a contents table giving pages, time and day for every item. The files below are its parts.

| File | What it is |
|---|---|
| `STAT2101-FINAL-BOOK.pdf` | The complete, timed book (459 pages, bookmarked) |
| `STAT2101-Final-01-Master-Sheet.pdf` | Every chapter (1–8, 10) in 3 dense pages, exam-room strategy and the 12 costliest traps |
| `STAT2101-Final-02-Formula-Map.pdf` | Every formula in four families, with the links between chapters |
| `STAT2101-Final-03-Probability-Playbook.pdf` | Any probability question (Ch 4, 5, 6, and inside 7–8): decision tree, words-to-math dictionary, solved models |
| `STAT2101-Final-04-Ch6-Ch7-Ch8-Decision-Guide.pdf` | How to tell Ch 6, 7 and 8 apart; hypotheses from words; all Ch 8 slide examples |
| `STAT2101-Final-05-Mind-Maps.pdf` | Course map + one landscape mind map per chapter |
| `STAT2101-Final-06-Mock-A-Questions.pdf` / `-Answers.pdf` | Mock final A: 15 MCQ + 8 structured questions, 100 marks, 3 h, full mark scheme and error-analysis table |
| `STAT2101-Final-07-Mock-B-Questions.pdf` / `-Answers.pdf` | Mock final B: same blueprint, new contexts |
| `STAT2101-Final-08-Mixed-Drill-Questions.pdf` / `-Answers.pdf` | 40 short questions with the chapter hidden; the answer key names the tool first |
| `STAT2101-Final-09-Table-B-Binomial.pdf` | Binomial Table B, n = 2–20 |

Rebuild: `cd src && Z=1.45 python3 master.py && node one.js master.json && python3 buildF.py && node make-pdf.js manifest.json && python3 mindmaps.py && node mm.js`; mocks, drill and Table B: `cd src/mock && python3 buildM.py && python3 drill.py && python3 tableB.py`, then `node ../../../common/make-pdf.js` on `manifestM.json`, `manifestD.json`, `manifestT.json`. All numbers are computed in code.

Book: `python3 src/book/buildbook.py` (also writes `Chapter6/8/10/*-COMPLETE.pdf`). R/lab content was removed from all sets; after rebuilding an older chapter, run `python3 ../common/strip_r.py <html files>` before rendering.
