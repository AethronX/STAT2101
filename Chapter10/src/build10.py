"""Build the Chapter 10 study set."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, "/home/user/STAT2101/common")
import chapset, figs10, qb10
c = dict(num="10", name="Correlation and Regression", out="/home/user/STAT2101/Chapter10", prefix="STAT2101-Ch10",
  series=[("00-Exam-Brief", "Chapter 10 Exam Brief", "00 · Exam brief"),
          ("01-Lesson-10-1-Correlation", "Lesson 10-1 Scatter Plots and Correlation", "01 · Lesson 10-1: scatter plots, r, test of ρ"),
          ("02-Lesson-10-2-10-3-Regression-and-R2", "Lessons 10-2 and 10-3 Regression and R²", "02 · Lessons 10-2, 10-3: line, prediction, residual, R²"),
          ("03-Questions", "Chapter 10 Exam Questions", "03 · Exam-style questions"),
          ("04-Answers", "Chapter 10 Full Answers", "04 · Full worked answers")],
  chips=[["<strong>Lessons</strong> 10-1 to 10-3", "<strong>No</strong> Extra Reading"], ["<strong>Slides</strong>"], ["<strong>Slides</strong>"],
         ["<strong>Exam-style</strong>", "<strong>No answers</strong>"], ["<strong>Every</strong> step shown"]],
  frags=[open(os.path.join(HERE, "frag10", f"{k:02d}.html"), encoding="utf-8").read() for k in range(3)],
  figs=figs10.build(), Q=qb10.Q, lessons=["10-1", "10-2", "10-3"],
  parts={"A": ("Part A · Concepts and quick computations (multiple choice)", "Give the letter and a one-line reason.", "1"),
         "B": ("Part B · Short exam problems", "Compute, test, interpret and find-the-mistake.", "2"),
         "C": ("Part C · Long structured questions", "Final-exam style, multi-part. Marks in brackets.", "3"),
         "D": ("Part D · True / false with justification", "The justification is the mark.", "4")},
  q_intro="""<ar t="طريقة الاستخدام">حل بالآلة الحاسبة وجدول F. ابنِ جدول المجاميع أولًا في كل سؤال بيانات. ثم صحّح من ملف الإجابات وارجع للدرس المكتوب على السؤال إذا أخطأت. الجزء C يشبه سؤال الفصل العاشر في النهائي.</ar>""",
  footer="<strong>Chapter 10 study set: 5 files + a one-page sheet.</strong> Built from Dr. Yasir's 2026 Chapter 10 deck. Textbook: Bluman, <em>Elementary Statistics</em>. Every number was computed by code; critical values from Table F. Extra Reading slides excluded.")
mp = chapset.build(c); print(mp)
