"""Book contents, study times and the day plan (single source for the front pages, bookmarks and stamps).
Every chapter: mind map -> full lessons (L) -> summary of rules (S) -> practice questions with answers (Q)."""
R = "/home/user/STAT2101/"
MM = R + "Final-Review/STAT2101-Final-05-Mind-Maps.pdf"
def c(n, slug): return f"{R}Chapter{n}/STAT2101-Ch{n}-{slug}.pdf"
def f(slug): return f"{R}Final-Review/STAT2101-Final-{slug}.pdf"
L4 = R + "Chapter4-Lessons/STAT2101-Ch4-"
S41 = R + "Chapter4/Sections-4-1-4-2/STAT2101-Ch4-4-1-4-2-"
S43 = R + "Chapter4/Sections-4-3-4-5/STAT2101-Ch4-4-3-4-5-"
DAYS = {1: "Fri 25", 2: "Sat 26", 3: "Sun 27", 4: "Mon 28", 5: "Tue 29"}
GROUPS = {"L": "Lessons (full)", "S": "Summary of rules", "Q": "Practice questions + answers"}
NEW = "Learn (new)"; OLD = "Review (full lessons)"

# (chapter key, title, mode, [(group, label, file, minutes, day)])
BOOK = [
 ("1", "Chapter 1 · The nature of probability and statistics", OLD, [
   ("L", "Lesson 1-1 Descriptive and inferential statistics", c(1, "01-Lesson-1-1-Descriptive-Inferential"), 10, 3),
   ("L", "Lesson 1-2 Variables and types of data", c(1, "02-Lesson-1-2-Variables-Data-Types"), 12, 3),
   ("L", "Lesson 1-3 Data collection and sampling", c(1, "03-Lesson-1-3-Sampling"), 13, 3),
   ("S", "Revision Pack 1-1 → 1-3", c(1, "04-Revision-Pack"), 10, 3),
   ("Q", "Questions", c(1, "05-Questions"), 20, 3),
   ("Q", "Answers", c(1, "06-Answers"), 0, 3)]),
 ("2", "Chapter 2 · Frequency distributions and graphs", OLD, [
   ("L", "Lesson 2-1 Organizing data", c(2, "01-Lesson-2-1-Organizing-Data"), 15, 3),
   ("L", "Lesson 2-2 Histograms, polygons, ogives", c(2, "02-Lesson-2-2-Histograms-Polygons-Ogives"), 15, 3),
   ("L", "Lesson 2-3 Other graphs", c(2, "03-Lesson-2-3-Other-Graphs"), 10, 3),
   ("S", "Revision Pack 2-1 → 2-3", c(2, "04-Revision-Pack"), 10, 3),
   ("Q", "Questions", c(2, "05-Questions"), 20, 3),
   ("Q", "Answers", c(2, "06-Answers"), 0, 3)]),
 ("3", "Chapter 3 · Data description", OLD, [
   ("L", "Lesson 3-1 Measures of central tendency", c(3, "01-Lesson-3-1-Central-Tendency"), 15, 3),
   ("L", "Lesson 3-2 Measures of variation", c(3, "02-Lesson-3-2-Variation"), 20, 3),
   ("L", "Lesson 3-3 Measures of position", c(3, "03-Lesson-3-3-Position"), 15, 3),
   ("L", "Lesson 3-4 Exploratory data analysis", c(3, "04-Lesson-3-4-EDA"), 10, 3),
   ("S", "Revision Pack 3-1 → 3-4", c(3, "05-Revision-Pack"), 15, 3),
   ("Q", "Questions", c(3, "06-Questions"), 25, 3),
   ("Q", "Answers", c(3, "07-Answers"), 0, 3)]),
 ("4", "Chapter 4 · Probability and counting rules", OLD, [
   ("L", "Lesson 4-1 Sample spaces and probability", L4 + "01-Lesson-4-1-Sample-Spaces-and-Probability.pdf", 30, 4),
   ("L", "Lesson 4-2 Addition rules", L4 + "02-Lesson-4-2-Addition-Rules.pdf", 12, 4),
   ("L", "Lesson 4-3 Multiplication rules and conditional probability", L4 + "03-Lesson-4-3-Multiplication-and-Conditional.pdf", 25, 4),
   ("L", "Lesson 4-4 Counting rules", L4 + "04-Lesson-4-4-Counting-Rules.pdf", 20, 4),
   ("L", "Lesson 4-5 Probability and counting rules", L4 + "05-Lesson-4-5-Probability-and-Counting.pdf", 13, 4),
   ("S", "One-page sheet 4-1 · 4-2", S41 + "One-Page-Sheet.pdf", 5, 4),
   ("S", "One-page sheet 4-3 → 4-5", S43 + "One-Page-Sheet.pdf", 5, 4),
   ("S", "Formula Sheet 4-1 → 4-5", L4 + "06-Formula-Sheet.pdf", 10, 4),
   ("S", "Which rule to use", L4 + "07-Which-Rule-to-Use.pdf", 5, 4),
   ("S", "Common traps", L4 + "08-Common-Traps.pdf", 5, 4),
   ("Q", "Questions 4-1 · 4-2", S41 + "Questions.pdf", 15, 4),
   ("Q", "Answers 4-1 · 4-2", S41 + "Answers.pdf", 0, 4),
   ("Q", "Questions 4-3 → 4-5", S43 + "Questions.pdf", 15, 4),
   ("Q", "Answers 4-3 → 4-5", S43 + "Answers.pdf", 0, 4),
   ("Q", "Review exercises, solved", L4 + "09-Review-Exercises-Solved.pdf", 5, 4)]),
 ("5", "Chapter 5 · Discrete probability distributions", OLD, [
   ("L", "Lesson 5-1 Probability distributions", c(5, "01-Lesson-5-1-Probability-Distributions"), 12, 4),
   ("L", "Lesson 5-2 Mean, variance, expectation", c(5, "02-Lesson-5-2-Mean-Variance-Expectation"), 13, 4),
   ("L", "Lesson 5-3 The binomial distribution", c(5, "03-Lesson-5-3-Binomial"), 20, 4),
   ("S", "Revision Pack 5-1 → 5-3", c(5, "04-Revision-Pack"), 10, 4),
   ("S", "One-page sheet", c(5, "07-One-Page-Sheet"), 5, 4),
   ("Q", "Questions", c(5, "05-Questions"), 30, 4),
   ("Q", "Answers", c(5, "06-Answers"), 0, 4)]),
 ("6", "Chapter 6 · The normal distribution", NEW, [
   ("L", "Lesson 6-1 · 6-2 Normal distribution and applications", c(6, "01-Lesson-6-1-6-2-Normal-Distribution"), 80, 1),
   ("L", "Lesson 6-3 The central limit theorem", c(6, "02-Lesson-6-3-Central-Limit-Theorem"), 60, 1),
   ("L", "Lesson 6-4 Normal approximation to the binomial", c(6, "03-Lesson-6-4-Normal-Approximation"), 60, 1),
   ("S", "One-page sheet", c(6, "06-One-Page-Sheet"), 10, 1),
   ("Q", "Questions (32)", c(6, "04-Questions"), 90, 1),
   ("Q", "Answers", c(6, "05-Answers"), 0, 1)]),
 ("7", "Chapter 7 · Confidence intervals and sample size", OLD, [
   ("L", "Lesson 7-1 Mean, σ known", c(7, "01-Lesson-7-1-Mean-Sigma-Known"), 30, 1),
   ("L", "Lesson 7-2 Mean, σ unknown", c(7, "02-Lesson-7-2-Mean-Sigma-Unknown"), 15, 1),
   ("L", "Lesson 7-3 Proportions", c(7, "03-Lesson-7-3-Proportions"), 20, 1),
   ("S", "Revision Pack 7-1 → 7-3", c(7, "04-Revision-Pack"), 15, 1),
   ("S", "One-page sheet", c(7, "07-One-Page-Sheet"), 5, 1),
   ("Q", "Questions", c(7, "05-Questions"), 30, 1),
   ("Q", "Answers", c(7, "06-Answers"), 0, 1)]),
 ("8", "Chapter 8 · Hypothesis testing", NEW, [
   ("L", "Lesson 8-1 Steps in hypothesis testing", c(8, "01-Lesson-8-1-Steps-in-Hypothesis-Testing"), 40, 2),
   ("L", "Lesson 8-2 z test for a mean", c(8, "02-Lesson-8-2-z-Test-for-a-Mean"), 50, 2),
   ("L", "Lesson 8-3 t test for a mean", c(8, "03-Lesson-8-3-t-Test-for-a-Mean"), 45, 2),
   ("L", "Lesson 8-4 z test for a proportion", c(8, "04-Lesson-8-4-z-Test-for-a-Proportion"), 35, 2),
   ("S", "One-page sheet", c(8, "07-One-Page-Sheet"), 10, 2),
   ("S", "Ch 6 · 7 · 8 decision guide (which chapter, which test)", f("04-Ch6-Ch7-Ch8-Decision-Guide"), 40, 2),
   ("Q", "Questions (31)", c(8, "05-Questions"), 75, 2),
   ("Q", "Answers", c(8, "06-Answers"), 0, 2)]),
 ("10", "Chapter 10 · Correlation and regression", NEW, [
   ("L", "Lesson 10-1 Correlation", c(10, "01-Lesson-10-1-Correlation"), 55, 2),
   ("L", "Lesson 10-2 · 10-3 Regression and R²", c(10, "02-Lesson-10-2-10-3-Regression-and-R2"), 70, 2),
   ("S", "One-page sheet", c(10, "05-One-Page-Sheet"), 10, 2),
   ("Q", "Questions (28)", c(10, "03-Questions"), 60, 2),
   ("Q", "Answers", c(10, "04-Answers"), 0, 2)]),
]
TAIL = [
 ("P", "Exam practice (no answers here)", "Test", [
   ("", "Mock Final A · 100 marks · 3 h", f("06-Mock-A-Questions"), 180, 3),
   ("", "Mock Final B · 100 marks · 3 h", f("07-Mock-B-Questions"), 180, 4),
   ("", "Mixed Drill · 40 questions, chapters hidden (optional)", f("08-Mixed-Drill-Questions"), 0, 0)]),
 ("A", "Answers and marking", "Correct", [
   ("", "Mock A answers + error table", f("06-Mock-A-Answers"), 75, 3),
   ("", "Mock B answers + error table", f("07-Mock-B-Answers"), 60, 4),
   ("", "Mixed Drill answers", f("08-Mixed-Drill-Answers"), 0, 0)]),
 ("N", "Whole-course sheets (final night and exam morning)", "Consolidate", [
   ("", "Master Sheet (whole course)", f("01-Master-Sheet"), 20, 4),
   ("", "Formula Map (every formula, linked)", f("02-Formula-Map"), 0, 0),
   ("", "Probability Playbook (Ch 4 · 5 · 6 question types)", f("03-Probability-Playbook"), 0, 0)]),
 ("T", "Tables (keep beside you)", "Use", [
   ("", "Table E · z", c(7, "09-z-Table"), 0, 0),
   ("", "Table F · t", c(7, "08-t-Table"), 0, 0),
   ("", "Table B · binomial", f("09-Table-B-Binomial"), 0, 0)]),
]
MMPAGE = {"1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "10": 9}   # 0-based page in Mind Maps

def ch(k, mm=True):   # refs for a whole chapter: mind map + every item
    out = [(k, "MM")] if mm else []
    for key, _, _, items in BOOK:
        if key == k: out += [(k, it[1]) for it in items]
    return out
def grp(k, g, extra=()):
    for key, _, _, items in BOOK:
        if key == k: return list(extra) + [(k, it[1]) for it in items if it[0] == g]

PLAN = {   # (block, minutes, [(chapter key, item-label prefix)])
 1: [("Ch 6 · mind map + Lesson 6-1 · 6-2", 82, [("6", "MM"), ("6", "Lesson 6-1")]), ("Lesson 6-3 CLT", 60, [("6", "Lesson 6-3")]),
     ("Lesson 6-4 approximation", 60, [("6", "Lesson 6-4")]), ("Ch 6 summary sheet", 10, grp("6", "S")),
     ("Ch 6 questions (check each with the answers)", 90, grp("6", "Q")),
     ("Ch 7 · mind map + lessons 7-1 → 7-3", 67, grp("7", "L", [("7", "MM")])), ("Ch 7 summary (pack + sheet)", 20, grp("7", "S")),
     ("Ch 7 questions", 30, grp("7", "Q"))],
 2: [("Ch 8 · mind map + Lesson 8-1", 42, [("8", "MM"), ("8", "Lesson 8-1")]), ("Lesson 8-2 z test", 50, [("8", "Lesson 8-2")]),
     ("Lesson 8-3 t test", 45, [("8", "Lesson 8-3")]), ("Lesson 8-4 proportion test", 35, [("8", "Lesson 8-4")]),
     ("Ch 8 summary sheet + Ch 6 · 7 · 8 decision guide", 50, grp("8", "S")), ("Ch 8 questions", 75, grp("8", "Q")),
     ("Ch 10 · mind map + Lesson 10-1", 57, [("10", "MM"), ("10", "Lesson 10-1")]), ("Lesson 10-2 · 10-3 regression", 70, [("10", "Lesson 10-2")]),
     ("Ch 10 summary sheet", 10, grp("10", "S")), ("Ch 10 questions", 60, grp("10", "Q"))],
 3: [("MOCK FINAL A (exam conditions, tables only)", 180, [("P", "Mock Final A")]), ("Mark Mock A + fill the error table", 75, [("A", "Mock A")]),
     ("Ch 1 · mind map, lessons, pack, questions", 67, ch("1")), ("Ch 2 · mind map, lessons, pack, questions", 72, ch("2")),
     ("Ch 3 · mind map + lessons 3-1 → 3-4", 62, grp("3", "L", [("3", "MM")])), ("Ch 3 summary + questions", 40, grp("3", "S") + grp("3", "Q"))],
 4: [("MOCK FINAL B (exam conditions, tables only)", 180, [("P", "Mock Final B")]), ("Mark Mock B + fill the error table", 60, [("A", "Mock B")]),
     ("Ch 4 · mind map + lessons 4-1 → 4-5", 102, grp("4", "L", [("4", "MM")])), ("Ch 4 summary sheets", 30, grp("4", "S")),
     ("Ch 4 questions", 35, grp("4", "Q")), ("Ch 5 · mind map + lessons 5-1 → 5-3", 47, grp("5", "L", [("5", "MM")])),
     ("Ch 5 summary + questions", 45, grp("5", "S") + grp("5", "Q")), ("Master Sheet (whole course)", 20, [("N", "Master")])],
}
START = {1: (8, 30), 2: (8, 30), 3: (8, 0), 4: (8, 0)}
