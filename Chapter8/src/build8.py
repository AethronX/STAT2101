"""Build the Chapter 8 study set."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, "/home/user/STAT2101/common")
import chapset, figs8, qb8
c = dict(num="8", name="Hypothesis Testing", out="/home/user/STAT2101/Chapter8", prefix="STAT2101-Ch8",
  series=[("00-Exam-Brief", "Chapter 8 Exam Brief", "00 · Exam brief"),
          ("01-Lesson-8-1-Steps-in-Hypothesis-Testing", "Lesson 8-1 Steps in Hypothesis Testing", "01 · Lesson 8-1: hypotheses, errors, steps"),
          ("02-Lesson-8-2-z-Test-for-a-Mean", "Lesson 8-2 z Test for a Mean", "02 · Lesson 8-2: z test"),
          ("03-Lesson-8-3-t-Test-for-a-Mean", "Lesson 8-3 t Test for a Mean", "03 · Lesson 8-3: t test"),
          ("04-Lesson-8-4-z-Test-for-a-Proportion", "Lesson 8-4 z Test for a Proportion", "04 · Lesson 8-4: proportion test"),
          ("05-Questions", "Chapter 8 Exam Questions", "05 · Exam-style questions"),
          ("06-Answers", "Chapter 8 Full Answers", "06 · Full worked answers")],
  chips=[["<strong>Lessons</strong> 8-1 to 8-4", "<strong>Final</strong> 45%"], ["<strong>Slides</strong>"], ["<strong>Slides</strong> + board"], ["<strong>Slides</strong> + board"], ["<strong>Slides</strong> + board"],
         ["<strong>Exam-style</strong>", "<strong>No answers</strong>"], ["<strong>Every</strong> step shown"]],
  frags=[open(os.path.join(HERE, "frag8", f"{k:02d}.html"), encoding="utf-8").read() for k in range(5)],
  figs=figs8.build(), Q=qb8.Q, lessons=["8-1", "8-2", "8-3", "8-4"],
  parts={"A": ("Part A · Concepts and quick computations (multiple choice)", "Give the letter and a one-line reason.", "1"),
         "B": ("Part B · Short exam problems", "Set-up, single tests, P-value intervals and find-the-mistake.", "2"),
         "C": ("Part C · Long structured questions", "Final-exam style, multi-part. Marks in brackets.", "3"),
         "D": ("Part D · True / false with justification", "The justification is the mark.", "4")},
  q_intro="""<ar t="طريقة الاستخدام">حل بالآلة الحاسبة وجدولي E و F. اكتب الخطوات الخمس كاملة في كل سؤال اختبار. ثم صحّح من ملف الإجابات وارجع للدرس المكتوب على السؤال إذا أخطأت. الجزء C يشبه سؤال الفصل الثامن في النهائي.</ar>""",
  footer="<strong>Chapter 8 study set: 7 files + a one-page sheet.</strong> Built from Dr. Yasir's 2026 Chapter 8 deck (with the handwritten board work). Textbook: Bluman, <em>Elementary Statistics</em>. Every number was computed by code; z values use Table E (two decimals) and t values Table F, as in the exam.")
mp = chapset.build(c); print(mp)
