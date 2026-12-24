"""Build the Chapter 6 study set."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, "/home/user/STAT2101/common")
import chapset, figs6, qb6
c = dict(num="6", name="The Normal Distribution", out="/home/user/STAT2101/Chapter6", prefix="STAT2101-Ch6",
  series=[("00-Exam-Brief", "Chapter 6 Exam Brief", "00 · Exam brief"),
          ("01-Lesson-6-1-6-2-Normal-Distribution", "Lessons 6-1 and 6-2 Normal Distribution", "01 · Lessons 6-1, 6-2: areas, inverse, normality"),
          ("02-Lesson-6-3-Central-Limit-Theorem", "Lesson 6-3 Central Limit Theorem", "02 · Lesson 6-3: CLT"),
          ("03-Lesson-6-4-Normal-Approximation", "Lesson 6-4 Normal Approximation", "03 · Lesson 6-4: normal approximation"),
          ("04-Questions", "Chapter 6 Exam Questions", "04 · Exam-style questions"),
          ("05-Answers", "Chapter 6 Full Answers", "05 · Full worked answers")],
  chips=[["<strong>Lessons</strong> 6-1 to 6-4", "<strong>Final</strong> 45%"], ["<strong>Slides</strong> + board work"], ["<strong>Slides</strong>"], ["<strong>Slides</strong>"],
         ["<strong>Exam-style</strong>", "<strong>No answers</strong>"], ["<strong>Every</strong> step shown"]],
  frags=[open(os.path.join(HERE, "frag6", f"{k:02d}.html"), encoding="utf-8").read() for k in range(4)],
  figs=figs6.build(), Q=qb6.Q, lessons=["6-1", "6-2", "6-3", "6-4"],
  parts={"A": ("Part A · Concepts and quick computations (multiple choice)", "Give the letter and a one-line reason.", "1"),
         "B": ("Part B · Short exam problems", "Reverse, compare and find-the-mistake problems.", "2"),
         "C": ("Part C · Long structured questions", "Final-exam style, multi-part. Marks in brackets.", "3"),
         "D": ("Part D · True / false with justification", "The justification is the mark.", "4")},
  q_intro="""<ar t="طريقة الاستخدام">حل بالآلة الحاسبة وجدول E فقط. ارسم المنحنى وظلّل لكل سؤال. ثم صحّح من ملف الإجابات وارجع للدرس المكتوب على السؤال إذا أخطأت. الجزء C يشبه سؤال الفصل السادس في النهائي.</ar>""",
  footer="<strong>Chapter 6 study set: 6 files + a one-page sheet.</strong> Built from Dr. Yasir's 2026 Chapter 6 deck (with the handwritten board work). Textbook: Bluman, <em>Elementary Statistics</em>. Every number was computed by code; areas use Table E with z rounded to two decimals, as in the exam.")
mp = chapset.build(c); print(mp)
