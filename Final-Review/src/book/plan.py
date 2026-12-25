"""The student's study order (single source for the numbered plan files, the Final Book, bookmarks and the timed plan).
Chapter sections: mind map -> full lessons (L) -> summary of rules (S) -> practice questions with answers (Q)."""
R = "/home/user/STAT2101/"
MM = R + "Final-Review/STAT2101-Final-05-Mind-Maps.pdf"
def c(n, slug): return f"{R}Chapter{n}/STAT2101-Ch{n}-{slug}.pdf"
def f(slug): return f"{R}Final-Review/STAT2101-Final-{slug}.pdf"
L4 = R + "Chapter4-Lessons/STAT2101-Ch4-"
S41 = R + "Chapter4/Sections-4-1-4-2/STAT2101-Ch4-4-1-4-2-"
S43 = R + "Chapter4/Sections-4-3-4-5/STAT2101-Ch4-4-3-4-5-"
DAYS = {1: "Fri 25 night", 2: "Sat 26", 3: "Sun 27", 4: "Mon 28"}
START = {1: (21, 50), 2: (8, 0), 3: (8, 0), 4: (8, 0)}
GROUPS = {"L": "Lessons (full)", "S": "Summary of rules", "Q": "Practice questions + answers"}
MMPAGE = {"1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "10": 9}   # 0-based page in Mind Maps

# (key, file slug, title, short, mode, [(group, label, pdf, minutes, day)])  in the student's order
SECTIONS = [
 ("10", "Ch10-Correlation-Regression", "Chapter 10 · Correlation and regression", "Ch 10", "New", [
   ("L", "Lesson 10-1 Correlation", c(10, "01-Lesson-10-1-Correlation"), 55, 1),
   ("L", "Lesson 10-2 · 10-3 Regression and R²", c(10, "02-Lesson-10-2-10-3-Regression-and-R2"), 70, 1),
   ("S", "One-page sheet", c(10, "05-One-Page-Sheet"), 10, 2),
   ("Q", "Questions (28)", c(10, "03-Questions"), 60, 2),
   ("Q", "Answers", c(10, "04-Answers"), 0, 2)]),
 ("5", "Ch05-Discrete-Distributions", "Chapter 5 · Discrete probability distributions", "Ch 5", "Review", [
   ("L", "Lesson 5-1 Probability distributions", c(5, "01-Lesson-5-1-Probability-Distributions"), 10, 2),
   ("L", "Lesson 5-2 Mean, variance, expectation", c(5, "02-Lesson-5-2-Mean-Variance-Expectation"), 10, 2),
   ("L", "Lesson 5-3 The binomial distribution", c(5, "03-Lesson-5-3-Binomial"), 15, 2),
   ("S", "Revision Pack 5-1 → 5-3", c(5, "04-Revision-Pack"), 10, 2),
   ("S", "One-page sheet", c(5, "07-One-Page-Sheet"), 5, 2),
   ("Q", "Questions", c(5, "05-Questions"), 25, 2),
   ("Q", "Answers", c(5, "06-Answers"), 0, 2)]),
 ("6", "Ch06-Normal-Distribution", "Chapter 6 · The normal distribution", "Ch 6", "New", [
   ("L", "Lesson 6-1 · 6-2 Normal distribution and applications", c(6, "01-Lesson-6-1-6-2-Normal-Distribution"), 80, 2),
   ("L", "Lesson 6-3 The central limit theorem", c(6, "02-Lesson-6-3-Central-Limit-Theorem"), 60, 2),
   ("L", "Lesson 6-4 Normal approximation to the binomial", c(6, "03-Lesson-6-4-Normal-Approximation"), 60, 2),
   ("S", "One-page sheet", c(6, "06-One-Page-Sheet"), 10, 2),
   ("Q", "Questions (32)", c(6, "04-Questions"), 90, 2),
   ("Q", "Answers", c(6, "05-Answers"), 0, 2)]),
 ("7", "Ch07-Confidence-Intervals", "Chapter 7 · Confidence intervals and sample size", "Ch 7", "Review", [
   ("L", "Lesson 7-1 Mean, σ known", c(7, "01-Lesson-7-1-Mean-Sigma-Known"), 25, 2),
   ("L", "Lesson 7-2 Mean, σ unknown", c(7, "02-Lesson-7-2-Mean-Sigma-Unknown"), 10, 2),
   ("L", "Lesson 7-3 Proportions", c(7, "03-Lesson-7-3-Proportions"), 15, 2),
   ("S", "Revision Pack 7-1 → 7-3", c(7, "04-Revision-Pack"), 15, 2),
   ("S", "One-page sheet", c(7, "07-One-Page-Sheet"), 5, 2),
   ("Q", "Questions", c(7, "05-Questions"), 25, 2),
   ("Q", "Answers", c(7, "06-Answers"), 0, 2)]),
 ("8", "Ch08-Hypothesis-Testing", "Chapter 8 · Hypothesis testing", "Ch 8", "New", [
   ("L", "Lesson 8-1 Steps in hypothesis testing", c(8, "01-Lesson-8-1-Steps-in-Hypothesis-Testing"), 40, 3),
   ("L", "Lesson 8-2 z test for a mean", c(8, "02-Lesson-8-2-z-Test-for-a-Mean"), 50, 3),
   ("L", "Lesson 8-3 t test for a mean", c(8, "03-Lesson-8-3-t-Test-for-a-Mean"), 45, 3),
   ("L", "Lesson 8-4 z test for a proportion", c(8, "04-Lesson-8-4-z-Test-for-a-Proportion"), 35, 3),
   ("S", "One-page sheet", c(8, "07-One-Page-Sheet"), 10, 3),
   ("Q", "Questions (31)", c(8, "05-Questions"), 75, 3),
   ("Q", "Answers", c(8, "06-Answers"), 0, 3)]),
 ("G", "Ch6-7-8-Decision-Guide", "Chapters 6 · 7 · 8 decision guide", "6·7·8 guide", "Bridge", [
   ("", "Which chapter, which test: z vs t, interval vs test, hypotheses from words", f("04-Ch6-Ch7-Ch8-Decision-Guide"), 40, 3)]),
 ("4", "Ch04-Probability-Counting", "Chapter 4 · Probability and counting rules", "Ch 4", "Review", [
   ("L", "Lesson 4-1 Sample spaces and probability", L4 + "01-Lesson-4-1-Sample-Spaces-and-Probability.pdf", 25, 3),
   ("L", "Lesson 4-2 Addition rules", L4 + "02-Lesson-4-2-Addition-Rules.pdf", 10, 3),
   ("L", "Lesson 4-3 Multiplication rules and conditional probability", L4 + "03-Lesson-4-3-Multiplication-and-Conditional.pdf", 20, 3),
   ("L", "Lesson 4-4 Counting rules", L4 + "04-Lesson-4-4-Counting-Rules.pdf", 15, 3),
   ("L", "Lesson 4-5 Probability and counting rules", L4 + "05-Lesson-4-5-Probability-and-Counting.pdf", 10, 3),
   ("S", "One-page sheet 4-1 · 4-2", S41 + "One-Page-Sheet.pdf", 5, 3),
   ("S", "One-page sheet 4-3 → 4-5", S43 + "One-Page-Sheet.pdf", 5, 3),
   ("S", "Formula Sheet 4-1 → 4-5", L4 + "06-Formula-Sheet.pdf", 10, 3),
   ("S", "Which rule to use", L4 + "07-Which-Rule-to-Use.pdf", 5, 3),
   ("S", "Common traps", L4 + "08-Common-Traps.pdf", 5, 3),
   ("Q", "Questions 4-1 · 4-2", S41 + "Questions.pdf", 10, 3),
   ("Q", "Answers 4-1 · 4-2", S41 + "Answers.pdf", 0, 3),
   ("Q", "Questions 4-3 → 4-5", S43 + "Questions.pdf", 10, 3),
   ("Q", "Answers 4-3 → 4-5", S43 + "Answers.pdf", 0, 3),
   ("Q", "Review exercises, solved", L4 + "09-Review-Exercises-Solved.pdf", 5, 3)]),
 ("PB", "Probability-Playbook", "Probability Playbook (every probability question type, Ch 4 · 5 · 6)", "Probability file", "Bridge", [
   ("", "Decision tree, words-to-math dictionary, solved models", f("03-Probability-Playbook"), 30, 3)]),
 ("3", "Ch03-Data-Description", "Chapter 3 · Data description", "Ch 3", "Review", [
   ("L", "Lesson 3-1 Measures of central tendency", c(3, "01-Lesson-3-1-Central-Tendency"), 12, 3),
   ("L", "Lesson 3-2 Measures of variation", c(3, "02-Lesson-3-2-Variation"), 15, 3),
   ("L", "Lesson 3-3 Measures of position", c(3, "03-Lesson-3-3-Position"), 12, 3),
   ("L", "Lesson 3-4 Exploratory data analysis", c(3, "04-Lesson-3-4-EDA"), 8, 3),
   ("S", "Revision Pack 3-1 → 3-4", c(3, "05-Revision-Pack"), 12, 3),
   ("Q", "Questions", c(3, "06-Questions"), 15, 3),
   ("Q", "Answers", c(3, "07-Answers"), 0, 3)]),
 ("2", "Ch02-Frequency-Graphs", "Chapter 2 · Frequency distributions and graphs", "Ch 2", "Review", [
   ("L", "Lesson 2-1 Organizing data", c(2, "01-Lesson-2-1-Organizing-Data"), 10, 4),
   ("L", "Lesson 2-2 Histograms, polygons, ogives", c(2, "02-Lesson-2-2-Histograms-Polygons-Ogives"), 10, 4),
   ("L", "Lesson 2-3 Other graphs", c(2, "03-Lesson-2-3-Other-Graphs"), 7, 4),
   ("S", "Revision Pack 2-1 → 2-3", c(2, "04-Revision-Pack"), 8, 4),
   ("Q", "Questions", c(2, "05-Questions"), 12, 4),
   ("Q", "Answers", c(2, "06-Answers"), 0, 4)]),
 ("1", "Ch01-Nature-of-Statistics", "Chapter 1 · The nature of probability and statistics", "Ch 1", "Review", [
   ("L", "Lesson 1-1 Descriptive and inferential statistics", c(1, "01-Lesson-1-1-Descriptive-Inferential"), 7, 4),
   ("L", "Lesson 1-2 Variables and types of data", c(1, "02-Lesson-1-2-Variables-Data-Types"), 8, 4),
   ("L", "Lesson 1-3 Data collection and sampling", c(1, "03-Lesson-1-3-Sampling"), 8, 4),
   ("S", "Revision Pack 1-1 → 1-3", c(1, "04-Revision-Pack"), 8, 4),
   ("Q", "Questions", c(1, "05-Questions"), 10, 4),
   ("Q", "Answers", c(1, "06-Answers"), 0, 4)]),
 ("MMF", "Mind-Maps", "Mind maps (whole course + every chapter)", "Mind maps", "Consolidate", [
   ("", "Course map and one map per chapter", MM, 30, 4)]),
 ("MS", "Master-Sheet", "Master Sheet (the whole course in 3 pages)", "Master sheet", "Consolidate", [
   ("", "Every chapter, exam-room strategy, the costliest traps", f("01-Master-Sheet"), 30, 4)]),
 ("FM", "Formula-Map", "Formula Map (every formula, linked across chapters)", "Formulas", "Consolidate", [
   ("", "Four formula families and the links between chapters", f("02-Formula-Map"), 40, 4)]),
 ("X", "Final-Exams", "Final exams: two mock finals, drill, tables", "Final exams", "Test", [
   ("", "Mock Final A · questions (100 marks, 3 h)", f("06-Mock-A-Questions"), 180, 4),
   ("", "Mock Final A · answers + error table", f("06-Mock-A-Answers"), 60, 4),
   ("", "Mock Final B · questions (Section A MCQ, timed 40 min)", f("07-Mock-B-Questions"), 40, 4),
   ("", "Mock Final B · answers", f("07-Mock-B-Answers"), 20, 4),
   ("", "Mixed Drill · questions (spare)", f("08-Mixed-Drill-Questions"), 0, 0),
   ("", "Mixed Drill · answers", f("08-Mixed-Drill-Answers"), 0, 0),
   ("", "Table E · z", c(7, "09-z-Table"), 0, 0),
   ("", "Table F · t", c(7, "08-t-Table"), 0, 0),
   ("", "Table B · binomial", f("09-Table-B-Binomial"), 0, 0)]),
]

def items(k, g=None):
    for s in SECTIONS:
        if s[0] == k: return [(k, it[1]) for it in s[5] if g is None or it[0] == g]
MMR = lambda k: [(k, "MM")]
PLAN = {   # (block, minutes, [(section key, item label)])
 1: [("Ch 10 · mind map + Lesson 10-1", 57, MMR("10") + items("10")[:1]), ("Lesson 10-2 · 10-3 regression", 70, items("10")[1:2])],
 2: [("Ch 10 summary + questions", 70, items("10", "S") + items("10", "Q")),
     ("Ch 5 · mind map + lessons + summary", 52, MMR("5") + items("5", "L") + items("5", "S")), ("Ch 5 questions", 25, items("5", "Q")),
     ("Ch 6 · mind map + Lesson 6-1 · 6-2", 82, MMR("6") + items("6")[:1]), ("Lesson 6-3 CLT", 60, items("6")[1:2]),
     ("Lesson 6-4 approximation", 60, items("6")[2:3]), ("Ch 6 summary + questions", 100, items("6", "S") + items("6", "Q")),
     ("Ch 7 · mind map + lessons + summary", 72, MMR("7") + items("7", "L") + items("7", "S")), ("Ch 7 questions", 25, items("7", "Q"))],
 3: [("Ch 8 · mind map + Lesson 8-1", 42, MMR("8") + items("8")[:1]), ("Lesson 8-2 z test", 50, items("8")[1:2]),
     ("Lesson 8-3 t test", 45, items("8")[2:3]), ("Lesson 8-4 proportion test", 35, items("8")[3:4]),
     ("Ch 8 summary + questions", 85, items("8", "S") + items("8", "Q")), ("Ch 6 · 7 · 8 decision guide", 40, items("G")),
     ("Ch 4 · mind map + lessons 4-1 → 4-5", 82, MMR("4") + items("4", "L")), ("Ch 4 summary + questions", 55, items("4", "S") + items("4", "Q")),
     ("Probability Playbook", 30, items("PB")), ("Ch 3 · mind map, lessons, pack, questions", 76, MMR("3") + items("3"))],
 4: [("Ch 2 · mind map, lessons, pack, questions", 49, MMR("2") + items("2")), ("Ch 1 · mind map, lessons, pack, questions", 43, MMR("1") + items("1")),
     ("Mind maps (all)", 30, items("MMF")), ("Master Sheet", 30, items("MS")), ("Formula Map", 40, items("FM")),
     ("MOCK FINAL A (exam conditions, tables only)", 180, items("X")[:1]), ("Mark Mock A + fill the error table", 60, items("X")[1:2]),
     ("Mock B Section A (15 MCQ, 40 min) + mark", 60, items("X")[2:4])],
}
