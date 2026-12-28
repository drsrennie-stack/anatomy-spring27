# BIO 004 Human Anatomy, Spring 2027 (Solano, Monday and Wednesday)

Course setup for Spring 2027, built the same way as the BIO 005 Spring 2027 physiology map (`solano-physiology-Sp27`), using the competencies and materials from the new build (`new-build-bio4-solano`). Dates come only from `Spring_2027_Syllabus_Schedule_MW.docx`.

## Files

| File | What it is |
|---|---|
| `index.html` | Course home page (the main address). Cinematic landing page with a daily encouraging reminder students can turn off. Leads to the course map and the Learning Guide. |
| `course-map.html` | Student course map web page. Week by week, exam filter, competency search, links to notes and drawing sheets, "mark this day done". Iframe ready for Canvas. |
| `BIO004-Course-Map-Student.pdf` | Out of date (Nov 2026): do not hand out. Use course-map.html. |
| `BIO004-Instructor-Guide.pdf` | Out of date (Nov 2026): use instructor-sequence.html. Same schedule with materials already built, a Ready checklist, and the placement calls to check. |
| `bio004-solano-competencies-master.csv` | All 193 competencies (Fall 2026 packet numbers and wording) with Spring lesson, lecture date, lecture exam, lab date, practical. |
| `bio004-solano-lesson-map.csv` | 29 lessons, L01 to L29, with competencies, dates, exam and materials. |
| `bio004-solano-spring2027-schedule.csv` | Day by day: lecture, chapter, lab, quiz, exam. |
| `compliance-notes.md` | Accessibility audit. |

## Exams (from the uploaded schedule)

- Practical I Mon Feb 8, Midterm I Wed Feb 10 (Ch 1, 2, 4, 5)
- Practical II Wed Mar 3, Midterm II Wed Mar 10 (Ch 6, 9, 10, 11, 18, 19)
- Practical III Mon Mar 29, Midterm III Mon Apr 12 (Ch 20, 21, 22, 23)
- Practical IV Wed Apr 28, Midterm IV Mon May 3 (Ch 17, 24, 25)
- Practical V Mon May 24, Final lecture exam Wed May 26

## Embed in Canvas

```html
<iframe id="bio004-home-sp27" src="https://drsrennie-stack.github.io/anatomy-spring27/" title="BIO 004 Human Anatomy, Spring 2027" style="width:100%;border:0;min-height:900px"></iframe>
```

Course map only:

```html
<iframe id="bio004-course-map-sp27" src="https://drsrennie-stack.github.io/anatomy-spring27/course-map.html" title="BIO 004 Course Map, Spring 2027" style="width:100%;border:0;min-height:900px"></iframe>
```

Each page sends its height with its own id (`bio004-home-sp27` for home, `bio004-course-map-sp27` for the course map). GitHub Pages must be turned on for this repo (Settings, Pages, deploy from main).
