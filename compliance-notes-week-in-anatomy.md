# Accessibility Compliance Notes

## 1. Project

- Project: "A week in Dr. Rennie's class" video page
- Files covered: week-in-anatomy.html, bio004-week-in-anatomy.mp4, week-in-anatomy-poster.jpg
- Date: November 29, 2026

## 2. WCAG version and level

Target: WCAG 2.2 AA.

| Criterion | Status |
|---|---|
| 1.2.2 Captions (prerecorded) | Met. Captions are burned into the video and match the narration. |
| 1.2.3 / 1.2.5 Media alternative | Met through the full transcript on the page. The visuals repeat what the narration says. |
| 1.3.1 Info and relationships | Met. One main landmark, one h1, native video and details elements. |
| 1.4.2 Audio control | Met. The video does not autoplay. |
| 1.4.3 Contrast, minimum | Met. See audit below. |
| 2.1.1 Keyboard | Met by design. Native video controls and the transcript toggle are keyboard operable. |
| 2.2.2 Pause, stop, hide | Met. Native controls. |
| 2.4.2 Page titled | Met. |
| 2.4.7 Focus visible | Met. 3px maroon outline. |
| 3.1.1 Language of page | Met. lang="en". |

## 3. Color contrast audit

Ratios were calculated with the WCAG relative luminance formula.

| Pair | Ratio |
|---|---|
| Navy #0B1530 on off-white #FAFAF9 | 17.3:1 |
| Gray #4A5A63 on off-white #FAFAF9 | 6.9:1 |
| Terra #A0522D on off-white #FAFAF9 (12px bold label) | 5.4:1 |
| White caption text on navy #0B1530 (in the video) | 18.0:1 |
| Maroon #8B3A2E on off-white #FAFAF9 (focus ring, video accents) | 7.3:1 |

Normal text needs 4.5:1 for AA and 7:1 for AAA. The focus ring needs 3:1.

## 4. Keyboard navigation flow

Tab order: video controls, then "Read the transcript". Verified by reading the markup. Not yet tabbed through in a live browser.

## 5. Screen reader testing

Not yet done. No screen reader was run on this page.

## 6. Known limitations and remediation plan

- Captions are burned in, so they cannot be turned off or restyled. A separate caption file can be added if selectable captions are wanted.
- The narration is a computer voice and was not listened to before delivery. Listen once for pronunciation before posting.
- Screen reader and live keyboard checks are still needed.

## 7. Reviewer

Prepared by Claude. Awaiting review by Dr. Sharilyn Rennie.
