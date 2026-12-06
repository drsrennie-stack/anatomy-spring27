# BIO 004 lectures and lecture videos (Spring 2027)

Each lecture page follows Dr. Rennie's format for every competency: read the competency, teach it, then two practice questions, with why the right answer is right and why each wrong answer is wrong.

- `l01-lecture.html`: Lecture L01, The Language of Anatomy (competencies 1 to 10). Videos play from `video/`.
- `video/`: one MP4 per competency, a WebVTT caption file, and a poster image. Captions are also embedded in each MP4.
- `compliance-notes.md`: accessibility notes.
- `tools/`: builders. `content_l01.py` holds the lecture text and questions; `build_video.py` renders the videos (Kokoro text to speech, Playwright, ffmpeg); `build_page.py` builds the page.

Upload the whole `lectures` folder so the page can find its videos.
