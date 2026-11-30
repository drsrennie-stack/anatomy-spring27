# Accessibility compliance notes: chalkcast

## 1. Project, files, date

- Project: chalkcast (student whiteboard recording studio)
- File covered: `teaching-studio.html` (student flow and Instructor setup)
- Date: November 22, 2026 (updated for assignment defense, bulk defense links, and the copy lock)
- Target: WCAG 2.2 Level AA, with AAA contrast where achievable

## 2. WCAG 2.2 status by criterion

Status words: Meets, Partly meets, Does not meet, Not tested.

| Criterion | Level | Status | Notes |
|---|---|---|---|
| 1.1.1 Non-text content | A | Partly meets | Icons, logo and decorative art are hidden from assistive technology or labeled. What a student draws on the whiteboard has no text alternative. |
| 1.2.1 to 1.2.5 Captions and audio description | A, AA | Partly meets | chalkcast makes no captions itself. The assignment instructions send the video through Canvas Studio, which adds automatic captions that a person must review and publish. See section 6. |
| 1.3.1 Info and relationships | A | Meets | Landmarks, one h1 per screen, labels tied to inputs, fieldsets with legends in Instructor setup. |
| 1.3.2 Meaningful sequence | A | Meets | Reading and focus order follow the visual order. |
| 1.4.1 Use of color | A | Meets | Recording state is shown in words ("Recording", "Not recording") as well as color. |
| 1.4.3 Contrast, minimum | AA | Meets | See section 3. |
| 1.4.6 Contrast, enhanced | AAA | Partly meets | Two pairs fall between 4.5 and 7. See section 3. |
| 1.4.4 Resize text | AA | Not tested | |
| 1.4.10 Reflow | AA | Partly meets | Layout adapts below 820 px. The whiteboard itself needs width and has not been tested at 320 px. |
| 1.4.11 Non-text contrast | AA | Meets | Button outlines and focus rings are white, gold or terra cotta on near-black, or navy on white. |
| 1.4.12 Text spacing | AA | Not tested | |
| 2.1.1 Keyboard | A | Partly meets | Every button, menu and field works by keyboard. Typed text can be placed on the board by keyboard. Freehand drawing, shapes, the Move tool and placing text at a chosen spot need a pointer. |
| 2.1.2 No keyboard trap | A | Meets | Verified by tabbing through every screen. |
| 2.2.1 Timing adjustable | A | Partly meets | The recording time limit is set by the instructor. Instructor setup makes time-and-a-half and double-time links for students with that accommodation; a student cannot extend the time on their own. Status notices disappear after 6 seconds. |
| 2.3.1 Three flashes | A | Meets | No flashing content. |
| 2.3.3 Animation from interactions | AAA | Meets | All motion is turned off when the device asks for reduced motion. |
| 2.4.1 Bypass blocks | A | Meets | Skip link at the top of the page. |
| 2.4.2 Page titled | A | Meets | |
| 2.4.3 Focus order | A | Meets | See section 4. |
| 2.4.6 Headings and labels | AA | Meets | |
| 2.4.7 Focus visible | AA | Meets | Gold ring on dark screens, terra cotta ring on white cards. |
| 2.5.7 Dragging movements | AA | Does not meet | Drawing and shapes require dragging. Typed text is the only non-drag way to add content. |
| 2.5.8 Target size, minimum | AA | Meets | Smallest targets are the color swatches at 34 px. |
| 3.1.1 Language of page | A | Meets | `lang="en"`. |
| 3.2.1, 3.2.2 On focus, on input | A | Meets | |
| 3.3.1 Error identification | A | Meets | Missing problem and missing camera or microphone are named in text. |
| 3.3.2 Labels or instructions | A | Meets | |
| 4.1.2 Name, role, value | A | Meets | Toggle buttons use `aria-pressed`. Icon buttons have accessible names. |
| 4.1.3 Status messages | AA | Meets | Notices use a polite live region. |

## 3. Color contrast audit

Ratios were calculated from the hex values in the file. AA needs 4.5 for normal text and 3 for large text. AAA needs 7 and 4.5.

| Text and background | Colors | Ratio | AA | AAA |
|---|---|---|---|---|
| White text on page background | #FFFFFF on #070A15 | 19.8 | Pass | Pass |
| Gold labels and phrases on page background | #D9B45A on #070A15 | 10.0 | Pass | Pass |
| Terra cotta "whiteboard" on page background (large text) | #C2734D on #070A15 | 5.5 | Pass | Pass |
| Navy text on white cards | #070A15 on #FFFFFF | 19.8 | Pass | Pass |
| Terra cotta labels and numerals on white cards | #8B3A2E on #FFFFFF | 7.7 | Pass | Pass |
| White text on terra cotta buttons | #FFFFFF on #8B3A2E | 7.7 | Pass | Pass |
| White text on red Recording button | #FFFFFF on #B3261E | 6.5 | Pass | Fail |
| Navy text on gold not-recording banner | #070A15 on #D9B45A | 10.0 | Pass | Pass |
| Terra cotta "Start" on the paint drop, where the word sits (21 px bold, counts as large text) | #8B3A2E on #D9B45A to #EBCF85 | 3.9 to 5.0 | Pass | Fail |
| Terra cotta "Start" against the drop's darkest edge (the word does not reach it) | #8B3A2E on #AD8530 | 2.3 | Fail | Fail |
| Navy text on instruction preview | #070A15 on #F2F3F6 | 17.8 | Pass | Pass |
| Terra cotta link on instruction preview | #8B3A2E on #F2F3F6 | 6.9 | Pass | Fail |

Disabled buttons are shown at reduced opacity and are exempt.

Light view (the switch in the top bar): text is navy #070A15 on white (19.8) or terra cotta #8B3A2E on white (7.7). Gold is used only for decoration and for the not-recording banner with navy text (10.0). The light view was checked by eye on the opening, step 1 and whiteboard screens, and was not otherwise re-audited.

## 4. Keyboard navigation flow verified

Checked in desktop Chrome by pressing Tab and Enter only.

- Opening: skip link, then Start.
- Step 1: focus moves to the heading, then the problem box, then Next.
- Step 2: Turn on camera and mic, Back, Go to the whiteboard.
- Whiteboard: Record, Change problem, Time limit, Add a page, Zoom in, Undo, Clear this page, Add a picture, the nine tools, the five colors, Size, the whiteboard, then the rubric checkboxes.
- With the Text tool chosen and focus on the whiteboard, Enter opens a text box, typing adds text, Enter places it.
- Step 4: each download screen in order, with focus moved to the screen heading.

## 5. Screen reader testing

None performed. No screen reader was available for this review. The markup was checked by reading the code only.

## 6. Known limitations and remediation plan

| Limitation | Plan |
|---|---|
| No captions or transcript made by chalkcast | For now, students submit the video through Canvas Studio, which captions it automatically; review and publish those captions. A built-in option is not solved. Speech-to-text built into browsers sends audio to an outside service, which breaks the privacy rule. An on-device option needs a large download and has not been built. Until then, caption any video that is shown to a class using the college's captioning service. |
| Freehand drawing and shapes need a mouse, finger or stylus | Typed text works by keyboard. Students who cannot use a pointer need an alternative way to complete the assignment through the instructor and DSPS. |
| The whiteboard PDF is a set of images with no text layer | Add real text for typed items and the rubric page in a later version. |
| The time limit cannot be extended by the student on their own | Done in part: the instructor can send a time-and-a-half or double-time link. Other multipliers are not offered yet. |
| In a defense, copy, cut, drag and the right-click menu are turned off on the page | This is on purpose, to protect the question. The question is still read to screen readers through a status message when it appears. A student who relies on copying text into another tool needs an alternative arranged through the instructor and DSPS. |
| The bulk defense links table can be wide on small screens | The table scrolls sideways inside its own box. It has a caption, column headers and row headers. Checked by keyboard in desktop Chrome only. |
| Not tested with a screen reader, on iPad, in Safari, or at 200 percent zoom | Test before the tool is offered for sale. |

## 7. Reviewer

Claude (automated checks in desktop Chrome and code review). Not yet reviewed by a person or with assistive technology.

## Update: November 27, 2026

Files covered: chalkcast-legal.html (new), index.html, chalkcast-instructor-home.html, chalkcast-demo.html (footer link added), teaching-studio.html (server-saved student references removed).

- chalkcast-legal.html: one h1, h2 for every section, a labelled "On this page" list, skip link, visible focus on links, link text says when it opens a new tab. Body text #1B2336 on #FFFFFF (about 15:1), links #8B3A2E on #FFFFFF (about 8:1), both pass AAA for normal text. No italics. Iframe height sender included with id chalkcast-legal. Internal links use target="_top".
- Keyboard: checked that every link is reachable in order and jump links land on the right section. Checked in headless Chrome only.
- Screen reader: not tested with a screen reader yet. Planned: VoiceOver on Safari.
- Known limit: the page has not had a legal review.
- Reviewer: Dr. Sharilyn Rennie (pending)

## Update: November 27, 2026 (demo page and question banks)

Files covered: chalkcast-demo.html, teaching-studio.html, chalkcast-sample-recording.mp4, chalkcast-sample-poster.jpg.

- Demo page: four sample question cards added, each an article with an h3, its own "Record this one" link with a full accessible name, and a details element for the starter rubric. Card text #1B2336 on #FFFFFF, tags #8B3A2E on #FFFFFF, both above 7:1.
- Sample recording: the camera circle now shows an illustrated student whose mouth moves with the computer voice. Captions unchanged. The page says the voice and the student are generated.
- Instructor setup: question banks now load from the server for signed-in subscribers. The Course list and the scope sentence are filled from the server. Owner-only upload section uses a labelled file input and a status message announced politely.
- Checked in headless Chrome only. Screen reader testing still pending.

## Update: November 28, 2026 (end of session)

File covered: teaching-studio.html.

- The last screen has a "Finish and turn off camera" button. It stops the camera and microphone, clears the recording from the page, and shows "Your session has ended." Focus moves to that heading and the change is announced through the status region.
- Tested in headless Chrome with a test camera: both tracks read "ended" after the button is pressed, and Start a new problem asks for the camera again.
- Later the same day: the camera and microphone now turn off on their own the moment a recording finishes. "Record again" turns them back on first. The last screen has a "Finish" button that shows "You are done." Retested the same way, including a second recording after Record again.
- November 28, 2026, afternoon: added a "Pencil only" switch above the whiteboard. It appears the first time a stylus touches the board, is a real button with aria-pressed, and its change is announced in the status region. Tested with simulated finger and pen strokes in headless Chrome. Not yet tested with a physical Apple Pencil.
- November 29, 2026: the automatic shutoff now also disconnects the microphone from the sound-level meter and from the recorder's stream before stopping it. Retested the full flow, including Record again.

## Update: November 29, 2026 (free version and founders membership)

Files covered: teaching-studio.html, index.html, chalkcast-demo.html, chalkcast-instructor-home.html, chalkcast-signin.html, chalkcast-legal.html, chalkcast-instructor-setup-guide.pdf, chalkcast-marketing-video.mp4 and .vtt.

- Instructor setup now opens for everyone. Member features (question packs, assignment defense, many defense links) show a plain explanation and a link when the instructor is not signed in as a member. The lock notice is ordinary text with a real link, and the question pack notice is a labelled dialog with a Close button.
- Selling page price section: two cards with the same heading level, text #060B1A and #1B2336 on #FFFFFF, links #8B3A2E on #FFFFFF, all above 7:1. "Membership" tags are text, not color alone.
- Marketing video: closing narration and on-screen price changed, caption file updated to match.
- Checked in headless Chrome: signed out, signed in without membership, signed in as a member, and with the server unreachable. Screen reader testing still pending.

## Update: November 29, 2026 (question bank pricing and six subjects)

Files covered: index.html, chalkcast-demo.html, chalkcast-instructor-home.html, chalkcast-signin.html, chalkcast-legal.html, teaching-studio.html, chalkcast-instructor-setup-guide.pdf, chalkcast-marketing-video.mp4 and .vtt, chalkcast-step-bank.jpg.

What changed: wording only, plus one replaced screenshot. "Question packs" is now "question banks". Prices read $39 a year for one bank, $79 a year for every bank, and founders every bank for $39 a year while enrolled, with the 30-day lapse rule. Subject statements now name the six banks.

Accessibility check: no new components, colors, or interactive elements. The two price cards keep the existing text and background pairs (navy #060B1A on white, 19.6:1, and white on navy). The replaced screenshot keeps its alt text, which still describes it. The marketing video captions file was updated to match the new narration line for line. Heading order, landmarks, focus order, and keyboard paths are unchanged.

Known limitations: the instructor walkthrough video still shows the earlier two-subject wording on screen. Per-bank access is not built yet, so every member sees every bank.

Reviewer: Claude, automated checks and visual review of rendered frames. Not yet checked with a screen reader on a physical device.

## Update: November 29, 2026 (visit counter and owner stats page)

Files covered: chalkcast-count.js (new), chalkcast-stats.html (new), index.html, chalkcast-demo.html, chalkcast-instructor-home.html, chalkcast-legal.html.

What changed: a small script adds 1 to a daily total when the selling page, demo page, or instructor home is opened, and when a demo or membership button is clicked. It sets no cookies, stores nothing on the device, and does nothing when the browser sends Do Not Track or Global Privacy Control. It is not loaded on teaching-studio.html. The legal page describes it. chalkcast-stats.html shows the totals to the owner only, after sign-in.

Accessibility check, chalkcast-stats.html (WCAG 2.2 AA):
- Structure: skip link, one main landmark, h1 then h2 per panel, footer.
- Tables: each has a caption, column headers with scope="col", and row headers with scope="row".
- Range buttons: real buttons in a fieldset with a legend, state shown with aria-pressed, reachable and operable by keyboard.
- Status messages: role="status" with aria-live="polite" for loading, results, and sign-in states.
- Focus: 3px gold outline on links and buttons.
- Contrast: white on #060B1A 19.6:1; #DADFEA on #060B1A 15.0:1; gold #D9B45A on #060B1A 10.0:1; #060B1A on gold button 10.0:1; maroon #8B3A2E numbers on white 7.9:1; #3A4257 hint text on white 9.9:1; #060B1A on white 19.6:1.
- Reflow: cards go from four columns to two to one; tables scroll sideways inside their card on narrow screens.
- No motion.

The visit counter adds no visible content and no focusable elements to the three pages it runs on.

Known limitations: the stats page was tested in a headless browser in three states (owner, signed out, signed in with another email) with sample numbers. It has not been checked with a screen reader on a physical device. Counts can be inflated by anyone who calls the counter directly, so treat them as a guide, not an audit.

Reviewer: Claude, automated checks and visual review.

## Update: November 29, 2026 (one-bank and every-bank memberships)

Files covered: teaching-studio.html, index.html, chalkcast-legal.html.

What changed: members with a one-bank membership see a "Choose your question bank" step the first time they open the question banks. The selling page links to the two regular membership checkouts. The legal page describes the one-bank choice.

Accessibility check, the choose step (WCAG 2.2 AA):
- The choices are radio buttons in a fieldset with a legend, each with a label joined by for and id. Arrow keys move between them.
- The confirm step puts keyboard focus on "Yes, keep this choice", and "Go back" returns focus to "Use this bank".
- Saving and error messages use the dialog's existing role="status" region.
- Contrast: #070A15 on white 19.6:1; white on maroon #8B3A2E buttons 7.9:1; #4A5060 helper text on white 8.1:1.
- The course, unit, and kind-of-question controls are hidden until a bank is chosen, so they are not reachable by keyboard or screen reader in that state.

Known limitations: tested in a headless browser with a stand-in server. Not yet tested with a real one-bank purchase or a screen reader on a physical device.

Reviewer: Claude, automated checks and visual review.

## Update: November 29, 2026 (Instructor setup: start choice, rubric builder, preview)

Files covered: teaching-studio.html.

What changed: Instructor setup shows one assignment at a time. Each assignment starts with a choice between Question bank and My own question. Without a membership the Question bank choice is greyed out and a small line links to the one-bank membership. The rubric is built in rows with optional points and a running total, and a preview shows what the student will see. The account box moved below the assignments.

Accessibility check (WCAG 2.2 AA):
- Start choice: two real buttons in a labelled group, state shown with aria-pressed and the visible word "(selected)", so color is not the only signal. The unavailable choice uses aria-disabled and stays focusable so screen reader users hear it and reach the explanation and link that follow.
- Rubric builder: each row's inputs have accessible names ("Rubric item 2", "Points for rubric item 2", "Remove rubric item 2"). Adding a row moves focus to it. Removing a row moves focus to the next row or to the Add button. The total is announced through role="status".
- One assignment at a time: Previous and Next are real buttons, disabled at the ends, and the position ("Assignment 2 of 3") is announced through role="status". Focus moves to the assignment name after a move.
- Preview: opened by a button with aria-expanded and aria-controls. It is real text, not an image.
- Contrast: #070A15 on white 19.6:1; helper text #4A5060 on white 8.1:1; disabled choice text #5A6070 on #F4F5F7 5.9:1; maroon #8B3A2E links on white 7.9:1; gold #D9B45A on navy #070A15 10.0:1; white on navy 19.6:1.
- Motion: the lift on the two choices is turned off under prefers-reduced-motion.
- Reflow: the two choices, rubric rows, and preview stack in one column on narrow screens.

Known limitations: tested in a headless browser, signed out and as a member. Not yet checked with a screen reader or on a tablet. Rubric points are shown to students as text beside each item ("2 pts"), and chalkcast does not add up a score.

Reviewer: Claude, automated checks and visual review.

## Update: November 29, 2026 (question bank box, wide two-column layout)

Files covered: teaching-studio.html.

What changed: the question bank box is wider (up to 1280px) and split in two. The left column holds Course, Unit, Competency, and Kind of question and stays in place. The right column holds the questions and scrolls on its own. Answer choices are listed one per line.

Accessibility check (WCAG 2.2 AA):
- Reading and focus order follow the visual order: title, Close, the left column controls, then the questions.
- The question column scrolls with the keyboard because it contains focusable controls (the answer disclosure and Use this question on each item).
- "Kind of question" is now a visible label joined to its button group with aria-labelledby.
- Reflow: under 820px wide the two columns stack and the whole box scrolls as one, so there is no two-way scrolling at 320px.
- Contrast is unchanged: #070A15 on white 19.6:1 and on #F4F5F7 17.9:1; #4A5060 on #F4F5F7 7.4:1; white on #8B3A2E 7.9:1.

Known limitations: tested in a headless browser at 1440px and 700px wide. Not yet checked with a screen reader or on a tablet.

Reviewer: Claude, automated checks and visual review.

## Update: November 29, 2026 (Instructor home and class defense sheet)

Files covered: teaching-studio.html.

What changed: Instructor setup opens on a home screen with four choices: Assign a question bank question, Write my own question, Ask a defense question, and My assignments and links. Each choice opens its own screen with a Back to Instructor home button. The defense screen has a class defense sheet: one row per student with a random ID and a question, built from a student count and a list of questions.

Accessibility check (WCAG 2.2 AA):
- Home choices are real buttons. The two that need membership use aria-disabled, stay focusable, and are followed by a line that explains why and links to membership and sign-in.
- Moving between screens puts keyboard focus on the new screen's heading, or on the first field for Write my own question, so screen reader users hear where they are. Back to Instructor home returns focus to the home heading.
- Defense sheet: a real table with a caption that states the row count, column headers with scope="col", and row numbers as row headers. Every input has an accessible name with its row number ("Student ID for row 3", "Defense question for row 3", "Remove row 3"). Adding a row moves focus into it. Removing a row moves focus to the next row.
- Status messages ("Sheet built with 5 rows") use the page's existing live region. Errors use role="alert".
- Contrast: #070A15 on white 19.6:1; #4A5060 on white 8.1:1; disabled choice text #5A6070 on #F4F5F7 5.9:1; #070A15 on #F4F5F7 17.9:1; maroon links #8B3A2E on white 7.9:1.
- Reflow: the four choices stack in one column on narrow screens, and the sheet scrolls sideways inside its own area.
- Motion: the lift on the choices is off under prefers-reduced-motion.

Privacy check: the Student ID column is never sent to the server. The app sends only the title, question, time, due date, points, and whiteboard choice for each row. Confirmed in a test that captured what was sent. The sheet is not saved in the browser.

Known limitations: tested in a headless browser, signed out and as a member, with a stand-in server. Not yet checked with a screen reader, on a tablet, or with real defense links made from the sheet.

Reviewer: Claude, automated checks and visual review.

## Launch screen and step-by-step setup (2026-11-29)

Files covered: teaching-studio.html (Instructor setup: launch screen, walkthrough, account view).

What changed: Instructor setup now opens on a dark launch screen with the chalkcast name and three choices (Question bank, My own question, Defense question). Question bank and My own question lead into a walkthrough that asks for one thing per screen: class, unit, competency, question, rubric, student preview, link. The account box moved to its own screen. My assignments and links and the defense sheet are unchanged.

WCAG 2.2 AA checks
- 1.3.1 Info and relationships: each screen has one h2; options are real buttons; every field has a label tied by for and id; the rubric rows carry accessible names.
- 1.4.3 and 1.4.11 Contrast on #070A15: white text 19.6:1, #DADFEA 14.6:1, gold #D9B45A 9.9:1, locked option text #AEB4C2 9.4:1, locked dashed border #8A90A0 6.1:1, gold button with #070A15 text 9.9:1, maroon #8B3A2E button with white text 8.0:1, question cards #070A15 on white 19.6:1.
- 1.4.10 Reflow: no sideways scrolling at 390 px; the three choices and the unit grid stack.
- 2.1.1 Keyboard: every option, Back, Next, Start over, rubric control and copy button is a native button, input or select.
- 2.4.3 Focus order: moving between screens places focus on the screen heading; an error on the question step moves focus to the field.
- 2.4.7 Focus visible: 3 px #F2D27A outline on the dark screens.
- 2.5.8 Target size: all buttons are at least 44 px tall.
- 4.1.2 Name, role, value: locked choices use aria-disabled and stay focusable so the reason is read; chosen options use aria-pressed and also show the word "selected"; the step count is a status region; errors use role alert.
- 2.3.3 and motion: hover lift and progress bar transitions turn off under prefers-reduced-motion.

Testing: Chrome headless with Playwright, signed out, member, and one-bank member choosing a bank; desktop 1200 px and phone 390 px. Screen reader pass with a person has not been done for these screens.

Known limits: the launch and walkthrough screens stay dark in Light view by design.

Reviewer: Dr. Sharilyn Rennie (pending).

## Demo is open, free version asks for an email (2026-11-29)

Files covered: index.html, chalkcast-demo.html, chalkcast-signin.html, chalkcast-legal.html.

What changed: every "Demo" and "Try the demo" link now opens the demo page directly, with no form. The form on the home page is now titled "Get the free version", and the buttons that used to open Instructor setup directly go to that form. "Instructor entrance" in the header and footer is now "Member sign in". The legal page calls the form the free version sign-up form. No layout, color or script changes.

WCAG 2.2 AA checks: link text states the destination (2.4.4); the same link has the same name on every page (3.2.4); the form heading is the jump target for "Get the free version" (2.4.3); internal links keep target="_top"; contrast and focus indicators are unchanged from the earlier audit.

Testing: links checked in the files and in a headless browser. Not yet checked on the live site.

Reviewer: Dr. Sharilyn Rennie (pending).
