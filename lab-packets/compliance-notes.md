# Compliance notes: semester lab packet

1. **Project**: BIO 004 Spring 2027, one lab packet for all five practicals. Files: semester-lab-packet.html (the page students open) and BIO004-Lab-Packet-All-Semester.pdf (the print copy, 54 pages). Date: December 28, 2026.
2. **WCAG 2.2**: axe-core (WCAG 2.0 to 2.2 A and AA rules, plus best practice), every section open, at 1280 and 360 px wide: 0 violations. Met by design: 1.3.1 (landmark, heading order, lists, table headers, a label on every checkbox and answer field), 1.4.1 (a checked box is not shown by color alone), 1.4.10 (no sideways page scroll at 360 px; wide muscle charts scroll inside their own box), 2.1.1, 2.4.1 skip link, 2.4.7, 2.5.8 (24 px checkboxes), 4.1.3 (clear message is announced). Normal text contrast meets AAA (1.4.6).
3. **Contrast on white**: charcoal #1B1B1D 17.2:1, gray #4A4A4F 8.8:1, dark oxblood #6F2D23 10.1:1, oxblood #8B3A2E 7.7:1 (also white on oxblood, the print button). All pass AAA. Field borders #6B6B70 5.3:1 (3:1 needed).
4. **Keyboard**: skip link, Calm mode, print link, practicals and lab days (native details, Enter or Space), checkboxes, answer fields, clear button (press twice). Wide charts can be scrolled with the arrow keys. Focus outline is 3 px oxblood.
5. **PDF**: PDF/UA-1, checked with the veraPDF library 1.30.4: passes. Page footers are marked as decoration so they are not read on every page. Built whole by tools/print_pdf.py; never merge it with another PDF.
6. **Screen reader**: structure reviewed in the page code only. No live test with NVDA, JAWS or VoiceOver yet.
7. **Known limits**: the printed packet needs handwriting; students who cannot write by hand can type in the web page. Checks and answers stay in one browser on one device, and are not sent anywhere. The page asks for no name.
8. **Reviewer**: Claude (build check), pending Dr. Rennie's review.
