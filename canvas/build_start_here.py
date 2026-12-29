"""Start Here module: seven native Canvas pages in the week-page look (white, hairline rows, circle icons).
No iframes. Output: canvas/weekly/start-here.json {course_id: [{title, body}]}.
Links to other Canvas pages are written as href="PAGE:<title>" and swapped in the browser for /courses/ID/pages/<url>.
Icons use src="ICON:<kind>.svg", swapped the same way as the week pages.
"""
import json, os, re
from build_weeks import (SP, INK, OX, GRAY, LINE, SHELLS, LEC_TIME, COMP, HELP, esc,
                         eyebrow, block, stats, todo_list, step)

HERE = os.path.dirname(os.path.abspath(__file__))
BYLINE = f'<p style="margin: 28px 0 0; padding-top: 14px; border-top: 1px solid {LINE}; color: {GRAY}; font-size: 14px;">Dr. Sharilyn Rennie</p>'
NEWTAB = f'<p style="margin: 10px 0 0; color: {GRAY}; font-size: 14px;">Links to other websites open in a new tab.</p>'

# Exam dates from bio004-solano-spring2027-schedule.csv; chapter groups from the syllabus (her Dec 28 calls).
EXAMS = [("Monday, February 8", "Practical Exam I", "Lab structures for Practical I", "pI"),
         ("Wednesday, February 10", "Midterm Exam I", "Chapters 1, 2, 4 and 5", None),
         ("Wednesday, March 3", "Practical Exam II", "Lab structures for Practical II", "pII"),
         ("Wednesday, March 10", "Midterm Exam II", "Chapters 6, 7, 8, 9, 18 and 19", None),
         ("Monday, March 29", "Practical Exam III", "Lab structures for Practical III", "pIII"),
         ("Monday, April 12", "Midterm Exam III", "Chapters 10, 11, 20, 21, 22 and 23", None),
         ("Wednesday, April 28", "Practical Exam IV", "Lab structures for Practical IV", "pIV"),
         ("Monday, May 3", "Midterm Exam IV", "Chapters 17, 24 and 25", None),
         ("Monday, May 24", "Practical Exam V", "Lab structures for Practical V", "pV"),
         ("Wednesday, May 26", "Final Lecture Exam", "Chapters 12, 13, 14 and 15", None)]

WEIGHTS = [("Team-Based Learning (TBL)", "25%", "14 TBL quizzes. Your iRAT, plus your team's tRAT boost when your iRAT is 70 percent or higher. Bonus TBLs can replace low scores."),
           ("Lecture exams", "30%", "Four midterms and the Final Lecture Exam."),
           ("Lab practicals", "30%", "Five practicals. Bring a pen. Pencils are not allowed."),
           ("Walkthrough check-offs", "5%", "On walkthrough days, you show me the packet you filled in at home. 2 points if every page is complete, 1 point if it is partly done (even one page missing), 0 if it is not done or you did not bring it."),
           ("Lab quizzes", "5%", "11 end-of-lab team questions."),
           ("Brain dumps", "5%", "At the end of lecture (or lab). Graded on honest effort.")]


def button(text, href, label=None):
    ext = not href.startswith("PAGE:")
    tgt = ' target="_blank" rel="noopener"' if ext else ""
    al = f' aria-label="{esc(label, quote=True)}"' if label else ""
    return (f'<a href="{href}"{tgt}{al} style="display: inline-block; margin: 6px 12px 6px 0; padding: 12px 20px; '
            f'background: {OX}; color: #ffffff; font-weight: bold; font-size: 16px; text-decoration: none; border: 2px solid {OX};">{esc(text)}</a>')


def button2(text, href, label=None):
    ext = not href.startswith("PAGE:")
    tgt = ' target="_blank" rel="noopener"' if ext else ""
    al = f' aria-label="{esc(label, quote=True)}"' if label else ""
    return (f'<a href="{href}"{tgt}{al} style="display: inline-block; margin: 6px 12px 6px 0; padding: 12px 20px; '
            f'background: #ffffff; color: {OX}; font-weight: bold; font-size: 16px; text-decoration: none; border: 2px solid {OX};">{esc(text)}</a>')


def head(eb, title, accent, lead):
    return (eyebrow(eb)
            + f'<h2 style="margin: 0 0 8px; font-size: 40px; line-height: 1.1; font-weight: 800; color: {INK};">{esc(title)} '
              f'<span style="font-weight: 300; color: {OX};">{esc(accent)}</span></h2>'
            + f'<p style="margin: 0 0 18px; font-size: 19px; line-height: 1.5; color: {INK};">{lead}</p>')


def para(t):
    return f'<p style="margin: 0 0 10px; color: {INK}; font-size: 16px; line-height: 1.6;">{t}</p>'


def bullets(items):
    lis = "".join(f'<li style="margin: 0 0 8px; line-height: 1.5;">{i}</li>' for i in items)
    return f'<ul style="margin: 0 0 10px; padding-left: 22px; color: {INK}; font-size: 16px;">{lis}</ul>'


def table(caption, cols, rows):
    th = "".join(f'<th scope="col" style="text-align: left; padding: 10px 12px 10px 0; border-bottom: 2px solid {INK}; color: {INK};">{esc(c)}</th>' for c in cols)
    trs = ""
    for r in rows:
        tds = f'<th scope="row" style="text-align: left; vertical-align: top; padding: 10px 12px 10px 0; border-bottom: 1px solid {LINE}; color: {INK};">{r[0]}</th>'
        tds += "".join(f'<td style="vertical-align: top; padding: 10px 12px 10px 0; border-bottom: 1px solid {LINE}; color: {INK};">{c}</td>' for c in r[1:])
        trs += f"<tr>{tds}</tr>"
    return (f'<table style="width: 100%; border-collapse: collapse; font-size: 16px; margin: 0 0 12px;">'
            f'<caption style="text-align: left; font-weight: bold; color: {INK}; padding: 0 0 8px; font-size: 17px;">{esc(caption)}</caption>'
            f'<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>')


def wrap(inner):
    return f'<div style="max-width: 1100px; color: {INK}; font-size: 16px;">{inner}{BYLINE}</div>'


def pages(shell):
    lab = shell["lab"]
    eb = "BIO 004 · Human Anatomy · Spring 2027"
    strip = stats([("Lecture", "Mon and Wed", f"5:30 to 6:45 pm, Room 118"),
                   ("Lab", "Mon and Wed", f"{lab}, Room 1137, Vacaville Center"),
                   ("First class", "Wed Jan 20", "Required. If you miss it, you will be dropped."),
                   ("Last day", "Wed May 26", "Final Lecture Exam")])
    out = []

    # 1 Welcome
    order = [("Course map", "This week and what is coming up", "PAGE:Course map"),
             ("Learning Guide", "Where everything lives", "PAGE:Learning Guide"),
             ("Syllabus", "How the course works and how your grade is built", "PAGE:Syllabus"),
             ("How each week works", "What a normal week looks like", "PAGE:How each week works"),
             ("Exam dates", "Every exam and practical, with what it covers", "PAGE:Exam dates"),
             ("Office hours and contact", "When and how to reach me", "PAGE:Office hours and contact")]
    w = head(eb, "Welcome to", "Human Anatomy", "I'm Dr. Sharilyn Rennie, and I'm your instructor this semester.")
    photo = (f'<div style="display: flex; flex-wrap: wrap; align-items: center; margin: 0 0 16px;">'
             f'<img src="PHOTO" alt="Dr. Sharilyn Rennie" width="140" height="182" style="width: 140px; height: 182px; object-fit: cover; margin: 0 20px 10px 0; border: 1px solid {LINE};">'
             f'<p style="flex: 1 1 220px; margin: 0 0 10px; color: {INK}; font-size: 16px; line-height: 1.6;">'
             f'I teach anatomy and physiology here at Solano and at American River College.</p></div>')
    w += block(1, "Welcome", "A note from me before we start.",
               photo + para("This course is the structure of the human body: cells and tissues first, then each organ system. "
                    "You will learn what each structure is called, where it is and what it is next to. "
                    "Where it helps, I connect it to what you will see in a clinic or a hospital, because that is where you will use it.")
               + para("I give you everything you need to learn this. You do not have to hunt for it online. "
                      "My walkthroughs, packets, notes and study guides match what is on the exams. "
                      "If you use a different textbook or other sources, it is your job to study at the level of my materials.")
               + para("You will draw a lot in here. Drawing a structure from memory shows you, and me, whether you really know it.")
               + para("This course moves fast. Do the work at home so class time can be practice. If you start to fall behind, come see me early. "
                      "Office hours are not for re-teaching the lecture. Bring your packet, your notes and your brain dumps, and show me what you are doing and how you are doing it. "
                      "Then we will build a plan to help you manage your time and study the material more efficiently."))
    w += strip
    w += block(2, "Your first class", "Wednesday, January 20. Nothing is due before then.",
               bullets(["Come to the first class. If you miss it, you will be dropped.",
                        "I hand out your printed lab packet and your Module 1 lecture notes that day. Bring the lab packet to every class after that.",
                        "You do not have to watch anything before the first class. If you want a head start, the Intro and Cell walkthroughs are already up."]))
    w += block(3, "Read these next", "In this order.", todo_list([(esc(a), esc(b), c) for a, b, c in order], ""))
    w += block(4, "Every week after that", "Open the module for that week.",
               para("Each week has one page. Start at 1 and work down. It tells you what to do at home, what we do in class and what we do in lab.")
               + button("Open the Learning Guide", SP + "learning-guide.html", "Open the Learning Guide, opens in a new tab")
               + button2("Open the course map", SP + "course-map.html", "Open the course map, opens in a new tab"))
    w += block(5, "Need help?", "Here is where to go.", todo_list([(esc(a), esc(b), c) for a, b, c in HELP], "") + NEWTAB)
    out.append(("Start here: Welcome to BIO 004", wrap(w)))

    # 2 Course map
    c = head(eb, "Course", "map", "The course map shows this week and what is coming up. Check it at the start of every week.")
    c += block(1, "What it shows", "One week at a time.",
               bullets(["Monday and Wednesday: what to do at home, what we do in class and what we do in lab.",
                        "What is coming up next, including exams.",
                        "Links to the packet, walkthrough and lecture video for each class day."]))
    c += block(2, "Open it", "It opens in a new tab.", button("Open the course map", SP + "course-map.html", "Open the course map, opens in a new tab")
               + button2("See every exam date", "PAGE:Exam dates"))
    out.append(("Course map", wrap(c)))

    # 3 Learning Guide
    g = head(eb, "Learning", "Guide", "If you can't find something, look in the Learning Guide first.")
    g += block(1, "What is in it", "Everything for the whole semester.",
               bullets(["The walkthroughs and packets for each class day.",
                        "Lecture notes for each module. These are reference. You do not need to print them. I give you a printed copy.",
                        "Your lab packet, the structure list for each practical, and the study guides.",
                        "Study tools: recall cards, brain dumps, games and practice exams.",
                        "Office hours, Study With Me and free tutoring."]))
    g += block(2, "Open it", "It opens in a new tab.", button("Open the Learning Guide", SP + "learning-guide.html", "Open the Learning Guide, opens in a new tab")
               + button2("All lecture videos", SP + "bio004-videos.html", "All lecture videos, opens in a new tab"))
    out.append(("Learning Guide", wrap(g)))

    # 4 Syllabus
    rows = [(esc(a), f'<strong>{b}</strong>', esc(t)) for a, b, t in WEIGHTS]
    s = head(eb, "The", "syllabus", "Read the syllabus. You are responsible for what is in it: grading, attendance, Team-Based Learning (TBL) and exams.")
    s += block(1, "Read it", "Same syllabus, three formats.",
               bullets(["Page by page in Canvas: the <strong>Syllabus, page by page</strong> module, right below this one.",
                        "The full syllabus as one web page.",
                        "A PDF you can print."])
               + button("Read the full syllabus online", SP + "syllabus.html", "Read the full syllabus online, opens in a new tab")
               + button2("Print (PDF)", SP + "BIO004-Spring2027-Syllabus.pdf", "Print the syllabus (PDF), opens in a new tab"))
    s += block(2, "How your grade is built", "Six parts that add up to 100 percent.",
               table("Grade weights", ["Part", "Weight", "What it is"], rows)
               + para("Scholar Points can add up to 2.5 percent extra credit. The syllabus explains how they work."))
    out.append(("Syllabus", wrap(s)))

    # 5 How each week works
    days = [("At home, before class", "Watch my walkthrough and fill in your printed packet as you go. The numbers match. Then draw your brain dump note sheets from memory. The full concept lecture video is optional."),
            ("Monday class (most weeks)", "Team-Based Learning. You take a short quiz alone (iRAT), then the same quiz with your team (tRAT). If you walk in after it starts, you get no credit for it."),
            ("Wednesday class (most weeks)", "Walkthrough check-off: show me the packet you filled in at home. Then I lecture on the topic and you work through it with your team."),
            ("End of lecture (or lab)", "Brain dump: write down everything you remember about the topic. I grade it on honest effort."),
            (f"Lab, {lab}", "Lab is your time to work. You use your lab packet with the models, slides and charts. Some labs end with a team lab quiz.")]
    h = head(eb, "How each week", "works", "Every week runs the same way.")
    h += block(1, "The weekly pattern", "Your week page lists exactly what is due each day.",
               table("A normal week", ["When", "What happens"], [(esc(a), esc(b)) for a, b in days]))
    h += block(2, "Exam weeks", "Exams replace the normal class or lab that day.",
               bullets(["Lecture exams and lab practicals are in person.",
                        "On exam days your phone goes on top of your backpack at the front of the room, silenced, where it can be seen.",
                        "Bring a pen to every lab practical. Pencils are not allowed."])
               + button2("See every exam date", "PAGE:Exam dates"))
    h += block(3, "What to bring to every class", "Keep it all in one binder.",
               bullets(["Your lab packet. I hand it out on the first day.",
                        "Your packet for that day, filled in at home.",
                        "Your lecture notes for the module. You do not need to print them. I give you a printed copy."]))
    out.append(("How each week works", wrap(h)))

    # 6 Exam dates
    rows = []
    for dte, name, covers, anchor in EXAMS:
        cov = esc(covers)
        if anchor:
            cov = f'<a href="{SP}lab-packets/semester-lab-packet.html#{anchor}" target="_blank" rel="noopener" style="color: {OX};">{esc(covers)}</a>'
        rows.append((esc(dte), f"<strong>{esc(name)}</strong>", cov))
    e = head(eb, "Exam", "dates", "Four midterms, five lab practicals and a Final Lecture Exam.")
    e += block(1, "Spring 2027 exams", "In date order.", table("Spring 2027 exam dates", ["Date", "Exam", "What it covers"], rows) + NEWTAB)
    e += block(2, "Exam day rules", "The same for every exam.",
               bullets(["Bring a pen to every lab practical. Pencils are not allowed.",
                        "Your phone goes on top of your backpack at the front of the room, silenced, where it can be seen. Smart watches and earbuds go in your backpack.",
                        "Missing an exam before the drop deadline means you will be dropped from the course."]))
    e += block(3, "How to study", "Study what is on the list, at the level on the list.",
               todo_list([("Competency list", "Everything the exams can ask", SP + COMP),
                          ("Lab packet", "Every structure for each practical", SP + "lab-packets/semester-lab-packet.html")], ""))
    out.append(("Exam dates", wrap(e)))

    # 7 Office hours
    hrs = [("Tuesday", "10 to 11 am"), ("Wednesday", "12 to 2 pm"), ("Thursday", "11 am to 12 pm")]
    o = head(eb, "Office hours", "and contact", "You do not need an appointment. Bring the work you have done.")
    o += block(1, "Office hours", "Conference room across from Room 1127.",
               table("Office hours", ["Day", "Time"], [(d, t) for d, t in hrs])
               + para("Office hours are not for re-teaching the lecture. Bring your packet, your notes and your brain dumps, and show me what you are doing and how you are doing it. "
                      "Then we will build a plan to help you manage your time and study the material more efficiently.")
               + para("If none of these times work, email me and we will set up an appointment."))
    o += block(2, "Email", "I reply within 48 to 72 hours on weekdays.",
               para("The best way to reach me is the Canvas Inbox. You can also email srennie@solano.edu.")
               + todo_list([("Email Dr. Rennie", "srennie@solano.edu", "mailto:srennie@solano.edu")], ""))
    o += block(3, "More help", "Both are free.", todo_list([(esc(a), esc(b), c) for a, b, c in HELP[1:]], "") + NEWTAB)
    out.append(("Office hours and contact", wrap(o)))
    return out


if __name__ == "__main__":
    def local(b):
        # links to other pages in this course: same tab, plain arrow
        b = re.sub(r'(<a href="PAGE:[^"]*") target="_blank" rel="noopener"', r'\1', b)
        b = re.sub(r'(<a href="PAGE:(?:(?!</a>).)*?)&#8599;', r'\1&#8594;', b, flags=re.S)
        return b.replace("<strong style=\"font-size: 16px; color: #1b1b1d;\">Email Dr. Rennie</strong>", "<strong style=\"font-size: 16px; color: #1b1b1d;\">Email me</strong>")
    data = {cid: [{"title": t, "body": local(b)} for t, b in pages(sh)] for cid, sh in SHELLS.items()}
    json.dump(data, open(os.path.join(HERE, "weekly", "start-here.json"), "w"), ensure_ascii=False)
    print("ok", {k: len(v) for k, v in data.items()})
