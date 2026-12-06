# Accessibility Compliance Notes

## 1. Project

- Project: BIO 004 Lecture L01, "Introduction: The Language of Anatomy" (written lecture page and 10 competency videos)
- Files covered: lectures/l01-lecture.html, lectures/video/BIO004-L01-C01 to C10 (.mp4, .vtt, -poster.png)
- Date: December 6, 2026 (restyled the same day: no italics, no side or bookend borders, maroon in place of rust orange)

## 2. WCAG version and level

Target: WCAG 2.2 AA, AAA where achievable.

| Criterion | Status |
|---|---|
| 1.1.1 Non-text content | Met. Videos have captions and a full text equivalent on the page. Decorative square and rule are aria-hidden. |
| 1.2.2 Captions (prerecorded) | Met. Each video has an English caption track (WebVTT, on by default in the page player) and the same captions embedded in the MP4 as a selectable track. Cues are timed per sentence from the narration audio. |
| 1.2.3 / 1.2.5 Audio description or media alternative | Met through the written lecture. Every narrated sentence appears on the page, and the slide content is shown as lists and tables. |
| 1.2.8 Media alternative (AAA) | Met. Full text alternative on the same page. |
| 1.3.1 Info and relationships | Met. One h1, h2 per competency, h3 per part; tables use th with scope and a caption; questions use fieldset and legend; radio inputs use label for/id. |
| 1.4.2 Audio control | Met. Videos never autoplay. |
| 1.4.3 / 1.4.6 Contrast | Met at AAA for all text except the 14px gray video note on off-white (6.9:1, AA). See the audit below. |
| 1.4.10 Reflow | Met. Single column under 640px; tables scroll horizontally inside their box. |
| 1.4.13 Content on hover or focus | Met. Glossary definitions open on hover, focus or click, stay open while hovered, and close with Escape or a click elsewhere. |
| 2.1.1 Keyboard | Met. Glossary terms are buttons; radios, Check my answer buttons, links and native video controls are all keyboard operable. |
| 2.4.1 Bypass blocks | Met. Skip link to main. |
| 2.4.7 Focus visible | Met. 3px maroon outline on every focusable element. |
| 3.3.1 Error identification | Met. "Choose an answer first." if Check is pressed with nothing selected. |
| 4.1.3 Status messages | Met. Answer feedback is in an aria-live="polite" region. |

## 3. Color contrast audit

| Pair | Ratio | Result |
|---|---|---|
| Navy #0B1530 on white #FFFFFF | 18.0:1 | AAA |
| Navy #0B1530 on off-white #FAFAF9 | 17.3:1 | AAA |
| Navy #0B1530 on navy-tint #ECEFF4 (correct answer row) | 15.7:1 | AAA |
| Maroon #8B3A2E on white (links, labels, letters) | 7.7:1 | AAA |
| White on maroon #8B3A2E (buttons) | 7.7:1 | AAA |
| Gray #4A5A63 on white / off-white | 7.2:1 / 6.9:1 | AAA / AA (captions under video, 14px) |
| Maroon #8B3A2E on off-white (eyebrows, headings) | 7.3:1 | AAA |
| White on navy #0B1530 (glossary popups, table headers) | 18.0:1 | AAA |
| Video cover: rose #D9A9A0 labels on #060A18 | 9.5:1 | AAA |
| Video cover: #F2F4F8 on #060A18 | 17.9:1 | AAA |

## 4. Keyboard navigation flow

Skip link, competency list (10 links), then per competency: video controls, glossary term buttons in reading order, question 1 radios, Check my answer, question 2 radios, Check my answer, Back to the top. Footer links last. Tab order verified by reading the markup. Glossary toggle and answer checking were tested by script in headless Chromium. Not yet walked through by a person with a keyboard.

## 5. Screen reader testing

Not yet done. No screen reader was run. Markup was built for it: landmarks (header, nav, main, footer), labelled sections, fieldset/legend questions, live feedback region.

## 6. Known limitations and remediation plan

- Narration is a computer voice (Kokoro, offline neural text to speech). Pronunciation of hard terms was set by hand, but no person has listened to the full videos yet. Listen before posting.
- The video frames that reuse the Foundations walkthrough slides inherit those slides' small caption text (about 12px at 1080p). The narration reads everything a student needs from them.
- Videos are stills with narration, not animated.
- Run NVDA or VoiceOver once on the page before the term starts.

## 7. Reviewer

Prepared by Claude. Awaiting review by Dr. Sharilyn Rennie.
