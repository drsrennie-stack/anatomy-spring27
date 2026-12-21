# Compliance notes: course sequence and image walkthroughs

1. **Project**: BIO 004 Spring 2027. Files: course-sequence.html, instructor-sequence.html, walkthroughs/walk-l05-integumentary.html, walkthroughs/walk-l05-integumentary-packet.html. Date: Dec 21, 2026.
2. **WCAG 2.2**: AA met (1.1.1 alt text on every image, 1.3.1 landmarks, headings, dl/ol structure, 1.4.3 contrast, 2.1.1 keyboard, 2.4.1 skip link, 2.4.7 focus visible, 2.5.8 targets 44px+, 4.1.3 aria-live on the walkthrough card). AAA met for normal text contrast (1.4.6). Reduced motion honored (zoom and fades off).
3. **Contrast**: charcoal #1B1B1D on white 17.2:1 pass AAA. Oxblood #8B3A2E on white 8.1:1 pass AAA. White on oxblood 8.1:1 pass AAA. Gray #4A4A4F on white 8.9:1 pass AAA. Gold #C9A14A used only for rules, rings and focus outlines (non-text 2.4:1 on white; rings also carry a white halo and sit on a dimmed image).
4. **Keyboard**: skip link, toggles, route stops, image card, Back, Next, page links. Arrow keys and Page Up/Down step through. Weeks open with Enter/Space (native details).
5. **Screen reader**: checked by DOM review only (no live screen reader in this environment). The step card is aria-live polite; the route marks the current stop with aria-current; packet numbers are announced as "Packet box N".
6. **Known limits**: spotlight rings point at her arrows; they do not trace exact layer outlines. Image text inside her photos (arrows) has no separate description beyond alt text and the card. Needs a real VoiceOver/NVDA pass before launch.
7. **Reviewer**: Claude (build check), pending Dr. Rennie's review.
