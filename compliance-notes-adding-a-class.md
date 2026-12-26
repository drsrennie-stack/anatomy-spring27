# Accessibility Compliance Notes

## 1. Project

- Project: Directions for students hoping to add BIOL 004 or BIOL 005, Spring 2027
- File covered: adding-a-class.html
- Date: December 26, 2026

## 2. WCAG version and level

Target: WCAG 2.2 AA, with AAA contrast for text.

| Criterion | Status |
|---|---|
| 1.1.1 Non-text content | Met. The photo has a text description. |
| 1.3.1 Info and relationships | Met. One h1, ordered h2 and h3 headings, real lists, labeled sections. |
| 1.4.3 / 1.4.6 Contrast | Met at AAA. See audit below. |
| 1.4.10 Reflow | Met. No sideways scrolling at 320 px wide. |
| 2.1.1 Keyboard | Met. Links, Calm mode and all question toggles work by keyboard. |
| 2.3.3 Animation | Met. The page has no motion. |
| 2.4.1 Bypass blocks | Met. Skip link is first. |
| 2.4.7 Focus visible | Met. 3 px oxblood outline. |
| 3.1.1 Language of page | Met. |
| 4.1.2 Name, role, value | Met. Native details/summary, button with aria-pressed. |

## 3. Color contrast audit (on white #FFFFFF)

| Text color | Ratio | Result |
|---|---|---|
| Charcoal #1B1B1D | 17.2:1 | Pass AAA |
| Oxblood #8B3A2E | 7.7:1 | Pass AAA |
| Oxblood dark #6F2D23 (hover) | 10.1:1 | Pass AAA |
| Gray #4A4A4F | 8.8:1 | Pass AAA |

Gold #C9A14A is used only for decorative lines.

## 4. Keyboard navigation flow

Tabbed through in Chromium: skip link, Calm mode, dates link, phone, email, OpenStax link, second dates link, seven questions. Order matches the page. The question toggles are outside the closed answers, so hidden links are skipped until opened.

## 5. Screen reader testing

Not yet done with a live screen reader. Structure was checked in the code only.

## 6. Known limitations and remediation plan

- Test once with VoiceOver or NVDA.
- Solano dates were read from the college's important dates page on December 26, 2026. Recheck if the college changes its calendar.

## 7. Reviewer

Prepared by Claude. Awaiting review by Dr. Sharilyn Rennie.
