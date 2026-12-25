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
START = {1: (22, 5), 2: (8, 0), 3: (8, 0), 4: (8, 0)}
GROUPS = {"L": "Lessons (full)", "S": "Summary of rules", "Q": "Practice questions + answers"}
MMPAGE = {"1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "10": 9}   # 0-based page in Mind Maps

# Parts: (key, -, title, short, mode, [(group, label, pdf, minutes, day)])
PARTS = {
 '10': ('10', '', 'Chapter 10 · Correlation and regression', 'Ch 10', 'New', [
   ('L', 'Lesson 10-1 Correlation', '/home/user/STAT2101/Chapter10/STAT2101-Ch10-01-Lesson-10-1-Correlation.pdf', 55, 1),
   ('L', 'Lesson 10-2 · 10-3 Regression and R²', '/home/user/STAT2101/Chapter10/STAT2101-Ch10-02-Lesson-10-2-10-3-Regression-and-R2.pdf', 70, 1),
   ('S', 'One-page sheet', '/home/user/STAT2101/Chapter10/STAT2101-Ch10-05-One-Page-Sheet.pdf', 10, 2),
   ('Q', 'Questions (28)', '/home/user/STAT2101/Chapter10/STAT2101-Ch10-03-Questions.pdf', 60, 2),
   ('Q', 'Answers', '/home/user/STAT2101/Chapter10/STAT2101-Ch10-04-Answers.pdf', 0, 2),
 ]),
 '5': ('5', '', 'Chapter 5 · Discrete probability distributions', 'Ch 5', 'Review', [
   ('L', 'Lesson 5-1 Probability distributions', '/home/user/STAT2101/Chapter5/STAT2101-Ch5-01-Lesson-5-1-Probability-Distributions.pdf', 10, 3),
   ('L', 'Lesson 5-2 Mean, variance, expectation', '/home/user/STAT2101/Chapter5/STAT2101-Ch5-02-Lesson-5-2-Mean-Variance-Expectation.pdf', 10, 3),
   ('L', 'Lesson 5-3 The binomial distribution', '/home/user/STAT2101/Chapter5/STAT2101-Ch5-03-Lesson-5-3-Binomial.pdf', 15, 3),
   ('S', 'Revision Pack 5-1 → 5-3', '/home/user/STAT2101/Chapter5/STAT2101-Ch5-04-Revision-Pack.pdf', 10, 3),
   ('S', 'One-page sheet', '/home/user/STAT2101/Chapter5/STAT2101-Ch5-07-One-Page-Sheet.pdf', 5, 3),
   ('Q', 'Questions', '/home/user/STAT2101/Chapter5/STAT2101-Ch5-05-Questions.pdf', 25, 3),
   ('Q', 'Answers', '/home/user/STAT2101/Chapter5/STAT2101-Ch5-06-Answers.pdf', 0, 3),
 ]),
 '6': ('6', '', 'Chapter 6 · The normal distribution', 'Ch 6', 'New', [
   ('L', 'Lesson 6-1 · 6-2 Normal distribution and applications', '/home/user/STAT2101/Chapter6/STAT2101-Ch6-01-Lesson-6-1-6-2-Normal-Distribution.pdf', 80, 2),
   ('L', 'Lesson 6-3 The central limit theorem', '/home/user/STAT2101/Chapter6/STAT2101-Ch6-02-Lesson-6-3-Central-Limit-Theorem.pdf', 60, 2),
   ('L', 'Lesson 6-4 Normal approximation to the binomial', '/home/user/STAT2101/Chapter6/STAT2101-Ch6-03-Lesson-6-4-Normal-Approximation.pdf', 60, 2),
   ('S', 'One-page sheet', '/home/user/STAT2101/Chapter6/STAT2101-Ch6-06-One-Page-Sheet.pdf', 10, 2),
   ('Q', 'Questions (32)', '/home/user/STAT2101/Chapter6/STAT2101-Ch6-04-Questions.pdf', 90, 2),
   ('Q', 'Answers', '/home/user/STAT2101/Chapter6/STAT2101-Ch6-05-Answers.pdf', 0, 2),
 ]),
 '7': ('7', '', 'Chapter 7 · Confidence intervals and sample size', 'Ch 7', 'Review', [
   ('L', 'Lesson 7-1 Mean, σ known', '/home/user/STAT2101/Chapter7/STAT2101-Ch7-01-Lesson-7-1-Mean-Sigma-Known.pdf', 25, 2),
   ('L', 'Lesson 7-2 Mean, σ unknown', '/home/user/STAT2101/Chapter7/STAT2101-Ch7-02-Lesson-7-2-Mean-Sigma-Unknown.pdf', 10, 2),
   ('L', 'Lesson 7-3 Proportions', '/home/user/STAT2101/Chapter7/STAT2101-Ch7-03-Lesson-7-3-Proportions.pdf', 15, 2),
   ('S', 'Revision Pack 7-1 → 7-3', '/home/user/STAT2101/Chapter7/STAT2101-Ch7-04-Revision-Pack.pdf', 15, 2),
   ('S', 'One-page sheet', '/home/user/STAT2101/Chapter7/STAT2101-Ch7-07-One-Page-Sheet.pdf', 5, 2),
   ('Q', 'Questions', '/home/user/STAT2101/Chapter7/STAT2101-Ch7-05-Questions.pdf', 25, 2),
   ('Q', 'Answers', '/home/user/STAT2101/Chapter7/STAT2101-Ch7-06-Answers.pdf', 0, 2),
 ]),
 '8': ('8', '', 'Chapter 8 · Hypothesis testing', 'Ch 8', 'New', [
   ('L', 'Lesson 8-1 Steps in hypothesis testing', '/home/user/STAT2101/Chapter8/STAT2101-Ch8-01-Lesson-8-1-Steps-in-Hypothesis-Testing.pdf', 40, 2),
   ('L', 'Lesson 8-2 z test for a mean', '/home/user/STAT2101/Chapter8/STAT2101-Ch8-02-Lesson-8-2-z-Test-for-a-Mean.pdf', 50, 3),
   ('L', 'Lesson 8-3 t test for a mean', '/home/user/STAT2101/Chapter8/STAT2101-Ch8-03-Lesson-8-3-t-Test-for-a-Mean.pdf', 45, 3),
   ('L', 'Lesson 8-4 z test for a proportion', '/home/user/STAT2101/Chapter8/STAT2101-Ch8-04-Lesson-8-4-z-Test-for-a-Proportion.pdf', 35, 3),
   ('S', 'One-page sheet', '/home/user/STAT2101/Chapter8/STAT2101-Ch8-07-One-Page-Sheet.pdf', 10, 3),
   ('Q', 'Questions (31)', '/home/user/STAT2101/Chapter8/STAT2101-Ch8-05-Questions.pdf', 75, 3),
   ('Q', 'Answers', '/home/user/STAT2101/Chapter8/STAT2101-Ch8-06-Answers.pdf', 0, 3),
 ]),
 'G': ('G', '', 'Chapters 6 · 7 · 8 decision guide', '6·7·8 guide', 'Bridge', [
   ('', 'Which chapter, which test: z vs t, interval vs test, hypotheses from words', '/home/user/STAT2101/Final-Review/STAT2101-Final-04-Ch6-Ch7-Ch8-Decision-Guide.pdf', 40, 3),
 ]),
 '4': ('4', '', 'Chapter 4 · Probability and counting rules', 'Ch 4', 'Review', [
   ('L', 'Lesson 4-1 Sample spaces and probability', '/home/user/STAT2101/Chapter4-Lessons/STAT2101-Ch4-01-Lesson-4-1-Sample-Spaces-and-Probability.pdf', 25, 3),
   ('L', 'Lesson 4-2 Addition rules', '/home/user/STAT2101/Chapter4-Lessons/STAT2101-Ch4-02-Lesson-4-2-Addition-Rules.pdf', 10, 3),
   ('L', 'Lesson 4-3 Multiplication rules and conditional probability', '/home/user/STAT2101/Chapter4-Lessons/STAT2101-Ch4-03-Lesson-4-3-Multiplication-and-Conditional.pdf', 20, 3),
   ('L', 'Lesson 4-4 Counting rules', '/home/user/STAT2101/Chapter4-Lessons/STAT2101-Ch4-04-Lesson-4-4-Counting-Rules.pdf', 15, 3),
   ('L', 'Lesson 4-5 Probability and counting rules', '/home/user/STAT2101/Chapter4-Lessons/STAT2101-Ch4-05-Lesson-4-5-Probability-and-Counting.pdf', 10, 3),
   ('S', 'One-page sheet 4-1 · 4-2', '/home/user/STAT2101/Chapter4/Sections-4-1-4-2/STAT2101-Ch4-4-1-4-2-One-Page-Sheet.pdf', 5, 3),
   ('S', 'One-page sheet 4-3 → 4-5', '/home/user/STAT2101/Chapter4/Sections-4-3-4-5/STAT2101-Ch4-4-3-4-5-One-Page-Sheet.pdf', 5, 3),
   ('S', 'Formula Sheet 4-1 → 4-5', '/home/user/STAT2101/Chapter4-Lessons/STAT2101-Ch4-06-Formula-Sheet.pdf', 10, 3),
   ('S', 'Which rule to use', '/home/user/STAT2101/Chapter4-Lessons/STAT2101-Ch4-07-Which-Rule-to-Use.pdf', 5, 3),
   ('S', 'Common traps', '/home/user/STAT2101/Chapter4-Lessons/STAT2101-Ch4-08-Common-Traps.pdf', 5, 3),
   ('Q', 'Questions 4-1 · 4-2', '/home/user/STAT2101/Chapter4/Sections-4-1-4-2/STAT2101-Ch4-4-1-4-2-Questions.pdf', 10, 3),
   ('Q', 'Answers 4-1 · 4-2', '/home/user/STAT2101/Chapter4/Sections-4-1-4-2/STAT2101-Ch4-4-1-4-2-Answers.pdf', 0, 3),
   ('Q', 'Questions 4-3 → 4-5', '/home/user/STAT2101/Chapter4/Sections-4-3-4-5/STAT2101-Ch4-4-3-4-5-Questions.pdf', 10, 3),
   ('Q', 'Answers 4-3 → 4-5', '/home/user/STAT2101/Chapter4/Sections-4-3-4-5/STAT2101-Ch4-4-3-4-5-Answers.pdf', 0, 3),
   ('Q', 'Review exercises, solved', '/home/user/STAT2101/Chapter4-Lessons/STAT2101-Ch4-09-Review-Exercises-Solved.pdf', 5, 3),
 ]),
 'PB': ('PB', '', 'Probability Playbook (every probability question type, Ch 4 · 5 · 6)', 'Probability file', 'Bridge', [
   ('', 'Decision tree, words-to-math dictionary, solved models', '/home/user/STAT2101/Final-Review/STAT2101-Final-03-Probability-Playbook.pdf', 30, 3),
 ]),
 '3': ('3', '', 'Chapter 3 · Data description', 'Ch 3', 'Review', [
   ('L', 'Lesson 3-1 Measures of central tendency', '/home/user/STAT2101/Chapter3/STAT2101-Ch3-01-Lesson-3-1-Central-Tendency.pdf', 12, 4),
   ('L', 'Lesson 3-2 Measures of variation', '/home/user/STAT2101/Chapter3/STAT2101-Ch3-02-Lesson-3-2-Variation.pdf', 15, 4),
   ('L', 'Lesson 3-3 Measures of position', '/home/user/STAT2101/Chapter3/STAT2101-Ch3-03-Lesson-3-3-Position.pdf', 12, 4),
   ('L', 'Lesson 3-4 Exploratory data analysis', '/home/user/STAT2101/Chapter3/STAT2101-Ch3-04-Lesson-3-4-EDA.pdf', 8, 4),
   ('S', 'Revision Pack 3-1 → 3-4', '/home/user/STAT2101/Chapter3/STAT2101-Ch3-05-Revision-Pack.pdf', 12, 4),
   ('Q', 'Questions', '/home/user/STAT2101/Chapter3/STAT2101-Ch3-06-Questions.pdf', 15, 4),
   ('Q', 'Answers', '/home/user/STAT2101/Chapter3/STAT2101-Ch3-07-Answers.pdf', 0, 4),
 ]),
 '2': ('2', '', 'Chapter 2 · Frequency distributions and graphs', 'Ch 2', 'Review', [
   ('L', 'Lesson 2-1 Organizing data', '/home/user/STAT2101/Chapter2/STAT2101-Ch2-01-Lesson-2-1-Organizing-Data.pdf', 10, 4),
   ('L', 'Lesson 2-2 Histograms, polygons, ogives', '/home/user/STAT2101/Chapter2/STAT2101-Ch2-02-Lesson-2-2-Histograms-Polygons-Ogives.pdf', 10, 4),
   ('L', 'Lesson 2-3 Other graphs', '/home/user/STAT2101/Chapter2/STAT2101-Ch2-03-Lesson-2-3-Other-Graphs.pdf', 7, 4),
   ('S', 'Revision Pack 2-1 → 2-3', '/home/user/STAT2101/Chapter2/STAT2101-Ch2-04-Revision-Pack.pdf', 8, 4),
   ('Q', 'Questions', '/home/user/STAT2101/Chapter2/STAT2101-Ch2-05-Questions.pdf', 12, 4),
   ('Q', 'Answers', '/home/user/STAT2101/Chapter2/STAT2101-Ch2-06-Answers.pdf', 0, 4),
 ]),
 '1': ('1', '', 'Chapter 1 · The nature of probability and statistics', 'Ch 1', 'Review', [
   ('L', 'Lesson 1-1 Descriptive and inferential statistics', '/home/user/STAT2101/Chapter1/STAT2101-Ch1-01-Lesson-1-1-Descriptive-Inferential.pdf', 7, 4),
   ('L', 'Lesson 1-2 Variables and types of data', '/home/user/STAT2101/Chapter1/STAT2101-Ch1-02-Lesson-1-2-Variables-Data-Types.pdf', 8, 4),
   ('L', 'Lesson 1-3 Data collection and sampling', '/home/user/STAT2101/Chapter1/STAT2101-Ch1-03-Lesson-1-3-Sampling.pdf', 8, 4),
   ('S', 'Revision Pack 1-1 → 1-3', '/home/user/STAT2101/Chapter1/STAT2101-Ch1-04-Revision-Pack.pdf', 8, 4),
   ('Q', 'Questions', '/home/user/STAT2101/Chapter1/STAT2101-Ch1-05-Questions.pdf', 10, 4),
   ('Q', 'Answers', '/home/user/STAT2101/Chapter1/STAT2101-Ch1-06-Answers.pdf', 0, 4),
 ]),
 'MMF': ('MMF', '', 'Mind maps (whole course + every chapter)', 'Mind maps', 'Consolidate', [
   ('', 'Course map and one map per chapter', '/home/user/STAT2101/Final-Review/STAT2101-Final-05-Mind-Maps.pdf', 30, 4),
 ]),
 'MS': ('MS', '', 'Master Sheet (the whole course in 3 pages)', 'Master sheet', 'Consolidate', [
   ('', 'Every chapter, exam-room strategy, the costliest traps', '/home/user/STAT2101/Final-Review/STAT2101-Final-01-Master-Sheet.pdf', 30, 4),
 ]),
 'FM': ('FM', '', 'Formula Map (every formula, linked across chapters)', 'Formulas', 'Consolidate', [
   ('', 'Four formula families and the links between chapters', '/home/user/STAT2101/Final-Review/STAT2101-Final-02-Formula-Map.pdf', 40, 4),
 ]),
 'TIPS': ('TIPS', '', 'A+ tips: smart study, the trap in every chapter, the exam room', 'A+ tips', 'Consolidate', [
   ('', 'Smart-study tips, the two key decisions, chapter traps, exam-room timing', f("10-A-Plus-Tips"), 10, 4),
 ]),
 'EX': ('EX', '', 'Mock finals and drill (questions) + tables', 'Exams', 'Test', [
   ('', 'Mock Final A · questions (100 marks, 3 h)', '/home/user/STAT2101/Final-Review/STAT2101-Final-06-Mock-A-Questions.pdf', 180, 4),
   ('', 'Mock Final B · questions (Section A MCQ, timed 40 min)', '/home/user/STAT2101/Final-Review/STAT2101-Final-07-Mock-B-Questions.pdf', 40, 4),
   ('', 'Mixed Drill · questions (spare)', '/home/user/STAT2101/Final-Review/STAT2101-Final-08-Mixed-Drill-Questions.pdf', 0, 0),
   ('', 'Table E · z', '/home/user/STAT2101/Chapter7/STAT2101-Ch7-09-z-Table.pdf', 0, 0),
   ('', 'Table F · t', '/home/user/STAT2101/Chapter7/STAT2101-Ch7-08-t-Table.pdf', 0, 0),
   ('', 'Table B · binomial', '/home/user/STAT2101/Final-Review/STAT2101-Final-09-Table-B-Binomial.pdf', 0, 0),
 ]),
 'ANS': ('ANS', '', 'Answers: Mock A, Mock B, Mixed Drill', 'Answers', 'Correct', [
   ('', 'Mock Final A · answers + error table', '/home/user/STAT2101/Final-Review/STAT2101-Final-06-Mock-A-Answers.pdf', 60, 4),
   ('', 'Mock Final B · answers', '/home/user/STAT2101/Final-Review/STAT2101-Final-07-Mock-B-Answers.pdf', 20, 4),
   ('', 'Mixed Drill · answers', '/home/user/STAT2101/Final-Review/STAT2101-Final-08-Mixed-Drill-Answers.pdf', 0, 0),
 ]),
}

# The student's 7 files: (slug, title, short, [part keys])
FILES = [
 ("Ch10-Correlation-Regression", "Chapter 10 · Correlation and regression", "Ch 10", ["10"]),
 ("Ch06-07-08-Normal-Intervals-Tests", "Chapters 6 · 7 · 8 + the decision guide that links them", "Ch 6·7·8", ["6", "7", "8", "G"]),
 ("Ch04-05-Probability", "Chapters 4 · 5 + the Probability Playbook that links them", "Ch 4·5", ["4", "5", "PB"]),
 ("Ch01-02-03-Descriptive", "Chapters 1 · 2 · 3", "Ch 1·2·3", ["1", "2", "3"]),
 ("Review-Maps-Sheets-Formulas-Tips", "Review: mind maps, Master Sheet, Formula Map, A+ tips", "Review", ["MMF", "MS", "FM", "TIPS"]),
 ("Exams", "Final exams: Mock A, Mock B, Mixed Drill + z, t, binomial tables", "Exams", ["EX"]),
 ("Answers", "Answers: Mock A, Mock B, Mixed Drill", "Answers", ["ANS"]),
]

def items(k, g=None):
    return [(k, it[1]) for it in PARTS[k][5] if g is None or it[0] == g]
MMR = lambda k: [(k, "MM")]
PLAN = {   # (block, minutes, [(part key, item label)])
 1: [("Ch 10 · mind map + Lesson 10-1", 57, MMR("10") + items("10")[:1]), ("Lesson 10-2 · 10-3 regression", 70, items("10")[1:2])],
 2: [("Ch 10 summary + questions", 70, items("10", "S") + items("10", "Q")),
     ("Ch 6 · mind map + Lesson 6-1 · 6-2", 82, MMR("6") + items("6")[:1]), ("Lesson 6-3 CLT", 60, items("6")[1:2]),
     ("Lesson 6-4 approximation", 60, items("6")[2:3]), ("Ch 6 summary + questions", 100, items("6", "S") + items("6", "Q")),
     ("Ch 7 · mind map + lessons + summary", 72, MMR("7") + items("7", "L") + items("7", "S")), ("Ch 7 questions", 25, items("7", "Q")),
     ("Ch 8 · mind map + Lesson 8-1", 42, MMR("8") + items("8")[:1])],
 3: [("Lesson 8-2 z test", 50, items("8")[1:2]), ("Lesson 8-3 t test", 45, items("8")[2:3]), ("Lesson 8-4 proportion test", 35, items("8")[3:4]),
     ("Ch 8 summary + questions", 85, items("8", "S") + items("8", "Q")), ("Ch 6 · 7 · 8 decision guide", 40, items("G")),
     ("Ch 4 · mind map + lessons 4-1 → 4-5", 82, MMR("4") + items("4", "L")), ("Ch 4 summary + questions", 55, items("4", "S") + items("4", "Q")),
     ("Ch 5 · mind map + lessons + summary", 52, MMR("5") + items("5", "L") + items("5", "S")), ("Ch 5 questions", 25, items("5", "Q")),
     ("Probability Playbook", 30, items("PB"))],
 4: [("Ch 1 · mind map, lessons, pack, questions", 43, MMR("1") + items("1")), ("Ch 2 · mind map, lessons, pack, questions", 49, MMR("2") + items("2")),
     ("Ch 3 · mind map, lessons, pack, questions", 76, MMR("3") + items("3")),
     ("Review: mind maps + Master Sheet + Formula Map + A+ tips", 110, items("MMF") + items("MS") + items("FM") + items("TIPS")),
     ("MOCK FINAL A (exam conditions, tables only)", 180, items("EX")[:1] + items("EX")[3:]), ("Mark Mock A + fill the error table", 60, items("ANS")[:1]),
     ("If time: Mock B Section A (15 MCQ, 40 min) + mark", 60, items("EX")[1:2] + items("ANS")[1:2])],
}
