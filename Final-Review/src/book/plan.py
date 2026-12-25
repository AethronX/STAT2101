"""Book contents, study times and the day plan (single source for the front pages, bookmarks and stamps)."""
R = "/home/user/STAT2101/"
MM = R + "Final-Review/STAT2101-Final-05-Mind-Maps.pdf"
def c(n, slug): return f"{R}Chapter{n}/STAT2101-Ch{n}-{slug}.pdf"
def f(slug): return f"{R}Final-Review/STAT2101-Final-{slug}.pdf"
L4 = R + "Chapter4-Lessons/STAT2101-Ch4-"
DAYS = {1: "Fri 25", 2: "Sat 26", 3: "Sun 27", 4: "Mon 28", 5: "Tue 29"}

# (chapter key, chapter title, mode, [(item label, file, page slice or None, minutes, day)])
# mind-map page index for each chapter opener is added by the builder
BOOK = [
 ("1", "Chapter 1 · The nature of probability and statistics", "Review", [
   ("Revision Pack 1-1 → 1-3", c(1, "04-Revision-Pack"), None, 25, 3)]),
 ("2", "Chapter 2 · Frequency distributions and graphs", "Review", [
   ("Revision Pack 2-1 → 2-3", c(2, "04-Revision-Pack"), None, 25, 3)]),
 ("3", "Chapter 3 · Data description", "Review", [
   ("Revision Pack 3-1 → 3-4", c(3, "05-Revision-Pack"), None, 35, 3)]),
 ("4", "Chapter 4 · Probability and counting rules", "Review", [
   ("Formula Sheet 4-1 → 4-5", L4 + "06-Formula-Sheet.pdf", None, 25, 3),
   ("Which rule to use", L4 + "07-Which-Rule-to-Use.pdf", None, 15, 3),
   ("Probability Playbook (Ch 4 · 5 · 6 question types)", f("03-Probability-Playbook"), None, 30, 3)]),
 ("5", "Chapter 5 · Discrete probability distributions", "Review", [
   ("Revision Pack 5-1 → 5-3", c(5, "04-Revision-Pack"), None, 20, 3),
   ("One-Page Sheet", c(5, "07-One-Page-Sheet"), None, 10, 3)]),
 ("6", "Chapter 6 · The normal distribution", "Learn (new)", [
   ("Exam brief", c(6, "00-Exam-Brief"), None, 10, 1),
   ("Lesson 6-1 · 6-2 Normal distribution", c(6, "01-Lesson-6-1-6-2-Normal-Distribution"), None, 80, 1),
   ("Lesson 6-3 Central limit theorem", c(6, "02-Lesson-6-3-Central-Limit-Theorem"), None, 60, 1),
   ("Lesson 6-4 Normal approximation", c(6, "03-Lesson-6-4-Normal-Approximation"), None, 60, 1),
   ("Questions (32)", c(6, "04-Questions"), None, 90, 1),
   ("Answers", c(6, "05-Answers"), None, 0, 1),
   ("One-Page Sheet", c(6, "06-One-Page-Sheet"), None, 10, 1)]),
 ("7", "Chapter 7 · Confidence intervals and sample size", "Review", [
   ("Revision Pack 7-1 → 7-3", c(7, "04-Revision-Pack"), None, 25, 4),
   ("One-Page Sheet", c(7, "07-One-Page-Sheet"), None, 10, 4)]),
 ("8", "Chapter 8 · Hypothesis testing", "Learn (new)", [
   ("Exam brief", c(8, "00-Exam-Brief"), None, 10, 1),
   ("Lesson 8-1 Steps in hypothesis testing", c(8, "01-Lesson-8-1-Steps-in-Hypothesis-Testing"), None, 40, 1),
   ("Lesson 8-2 z test for a mean", c(8, "02-Lesson-8-2-z-Test-for-a-Mean"), None, 50, 1),
   ("Lesson 8-3 t test for a mean", c(8, "03-Lesson-8-3-t-Test-for-a-Mean"), None, 45, 1),
   ("Lesson 8-4 z test for a proportion", c(8, "04-Lesson-8-4-z-Test-for-a-Proportion"), None, 35, 2),
   ("Questions (31)", c(8, "05-Questions"), None, 80, 2),
   ("Answers", c(8, "06-Answers"), None, 0, 2),
   ("One-Page Sheet", c(8, "07-One-Page-Sheet"), None, 10, 2),
   ("Bridge: Ch 6 · 7 · 8 decision guide", f("04-Ch6-Ch7-Ch8-Decision-Guide"), None, 40, 2)]),
 ("10", "Chapter 10 · Correlation and regression", "Learn (new)", [
   ("Exam brief", c(10, "00-Exam-Brief"), None, 10, 2),
   ("Lesson 10-1 Correlation", c(10, "01-Lesson-10-1-Correlation"), None, 55, 2),
   ("Lesson 10-2 · 10-3 Regression and R²", c(10, "02-Lesson-10-2-10-3-Regression-and-R2"), None, 70, 2),
   ("Questions (28)", c(10, "03-Questions"), None, 70, 2),
   ("Answers", c(10, "04-Answers"), None, 0, 2),
   ("One-Page Sheet", c(10, "05-One-Page-Sheet"), None, 10, 2)]),
]
TAIL = [
 ("P", "Exam practice (no answers here)", "Test", [
   ("Mixed Drill · 40 questions, chapters hidden", f("08-Mixed-Drill-Questions"), None, 60, 2),
   ("Mock Final A · 100 marks · 3 h", f("06-Mock-A-Questions"), None, 180, 3),
   ("Mock Final B · 100 marks · 3 h", f("07-Mock-B-Questions"), None, 180, 4)]),
 ("A", "Answers and marking", "Correct", [
   ("Mixed Drill answers", f("08-Mixed-Drill-Answers"), None, 20, 2),
   ("Mock A answers + error table", f("06-Mock-A-Answers"), None, 75, 3),
   ("Mock B answers + error table", f("07-Mock-B-Answers"), None, 60, 4)]),
 ("N", "Final night and exam morning", "Consolidate", [
   ("Formula Map (every formula, linked)", f("02-Formula-Map"), None, 30, 4),
   ("Master Sheet (whole course)", f("01-Master-Sheet"), None, 20, 4)]),
 ("T", "Tables (keep beside you)", "Use", [
   ("Table E · z", c(7, "09-z-Table"), None, 0, 0),
   ("Table F · t", c(7, "08-t-Table"), None, 0, 0),
   ("Table B · binomial", f("09-Table-B-Binomial"), None, 0, 0)]),
]
MMPAGE = {"1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "10": 9}   # 0-based page in Mind Maps

# Day plan: ordered blocks per day (what, minutes). Labels match items above.
PLAN = {   # (block, minutes, [(chapter key, item-label prefix)])  "MM" = the chapter's mind-map opener
 1: [("Ch 6 · mind map + exam brief", 12, [("6", "MM"), ("6", "Exam brief")]), ("Lesson 6-1 · 6-2", 80, [("6", "Lesson 6-1")]),
     ("Lesson 6-3 CLT", 60, [("6", "Lesson 6-3")]), ("Lesson 6-4 approximation", 60, [("6", "Lesson 6-4")]),
     ("Ch 6 questions (check each part with the answers)", 90, [("6", "Questions"), ("6", "Answers")]), ("Ch 6 one-page sheet", 10, [("6", "One-Page")]),
     ("Ch 8 · mind map + exam brief", 12, [("8", "MM"), ("8", "Exam brief")]), ("Lesson 8-1 steps", 40, [("8", "Lesson 8-1")]),
     ("Lesson 8-2 z test", 50, [("8", "Lesson 8-2")]), ("Lesson 8-3 t test", 45, [("8", "Lesson 8-3")])],
 2: [("Lesson 8-4 proportion test", 35, [("8", "Lesson 8-4")]), ("Ch 8 questions", 80, [("8", "Questions"), ("8", "Answers")]),
     ("Ch 8 one-page sheet", 10, [("8", "One-Page")]), ("Ch 6 · 7 · 8 decision guide", 40, [("8", "Bridge")]),
     ("Ch 10 · mind map + exam brief", 12, [("10", "MM"), ("10", "Exam brief")]), ("Lesson 10-1 correlation", 55, [("10", "Lesson 10-1")]),
     ("Lesson 10-2 · 10-3 regression", 70, [("10", "Lesson 10-2")]), ("Ch 10 questions", 70, [("10", "Questions"), ("10", "Answers")]),
     ("Ch 10 one-page sheet", 10, [("10", "One-Page")]), ("Mixed Drill (timed 60 min) + check", 80, [("P", "Mixed"), ("A", "Mixed")])],
 3: [("MOCK FINAL A (exam conditions, tables only)", 180, [("P", "Mock Final A")]), ("Mark Mock A + fill the error table", 75, [("A", "Mock A")]),
     ("Ch 1 revision pack", 27, [("1", "MM"), ("1", "Revision")]), ("Ch 2 revision pack", 27, [("2", "MM"), ("2", "Revision")]),
     ("Ch 3 revision pack", 37, [("3", "MM"), ("3", "Revision")]),
     ("Ch 4 formula sheet + which rule + playbook", 72, [("4", "MM"), ("4", "Formula"), ("4", "Which"), ("4", "Probability")]),
     ("Ch 5 revision pack + sheet", 32, [("5", "MM"), ("5", "Revision"), ("5", "One-Page")])],
 4: [("MOCK FINAL B (exam conditions, tables only)", 180, [("P", "Mock Final B")]), ("Mark Mock B + fill the error table", 60, [("A", "Mock B")]),
     ("Ch 7 revision pack + sheet", 37, [("7", "MM"), ("7", "Revision"), ("7", "One-Page")]),
     ("Redo every wrong question from Mock A, Mock B and the Drill", 45, []),
     ("Formula Map", 30, [("N", "Formula")]), ("Master Sheet", 20, [("N", "Master")])],
}
START = {1: (9, 0), 2: (9, 0), 3: (8, 0), 4: (8, 0)}
