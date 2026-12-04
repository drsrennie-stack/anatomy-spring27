# Compliance notes: BIO 004 Spring 2027 Canvas modules

1. **Project and files**: BIO 004 Human Anatomy, Spring 2027, Canvas modules. `BIO004-Spring2027-Canvas-Modules.imscc` (45 Canvas pages) and `build_canvas_package.py`. December 4, 2026.

2. **WCAG 2.2 level**
   - 1.1.1 Non-text content: AA. No images in pages; every iframe has a `title`.
   - 1.3.1 Info and relationships: AA. Canvas page title is the h1; content uses h2 and h3 in order. Tables have `caption`, `th scope="col"` and row headers.
   - 1.4.3 / 1.4.6 Contrast: body text AAA; eyebrow text AA (see table).
   - 2.4.4 Link purpose: AAA. Every link names its destination ("Worksheet: Module 1 Cell Anatomy", "Unit 1 lecture notes packet (PDF)").
   - 3.2.5 Change on request: links open in a new tab, and every page says so in visible text. File type (PDF) is in the link text.
   - 2.1.1 Keyboard: AA. Only native links and iframes; no custom controls.

3. **Contrast audit**

   | Text / background | Ratio | Result |
   |---|---|---|
   | Navy #0B1530 on white (body, h2, lists) | 18.04:1 | AAA pass |
   | Terra-dark #A0522D on white (h3, 18.7px bold) | 5.62:1 | AAA pass (large text) |
   | Terra-dark #A0522D on white (eyebrow, 12px) | 5.62:1 | AA pass, AAA fail |
   | White on maroon #8B3A2E (buttons) | 7.66:1 | AAA pass |
   | Maroon #8B3A2E on white ([TO CONFIRM] labels) | 7.66:1 | AAA pass |
   | Gold #B8924A section rules | decorative | n/a |

4. **Keyboard flow**: Canvas module list > page > links in reading order > "Open in a new tab" button > iframe content. Checked in the HTML preview with Tab only.

5. **Screen reader**: Not yet tested inside Canvas. Structure checked in the preview (heading outline, table headers, link names). To do: VoiceOver or NVDA pass on the imported pages.

6. **Known limitations**
   - Canvas strips scripts, so the embedded pages cannot resize themselves; heights are fixed (1100 to 1600 px). Mitigation: "Open in a new tab" button above every embed.
   - Eyebrow text meets AA, not AAA. Remediation: switch eyebrow color to maroon #8B3A2E if AAA is required.
   - 71 links point to PDFs on the Fall 2026 site (new-build-bio4-solano). Same links the course map uses; not verified live from the build machine.

7. **Reviewer**: Claude (build check). Dr. Sharilyn Rennie to review in Canvas before publishing.
