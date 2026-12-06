#!/usr/bin/env python3
"""College-required information pages for the Spring 2027 BIO 004 Canvas shells.

Same information as the Solano Spring 2027 Blueprint syllabus template, rewritten as
Canvas pages in the course style. Links are written as {{L:link text}} tokens; the
uploader swaps each token for the exact href found in the shell's Blueprint syllabus,
so no college URL is retyped by hand.
Output: canvas/college-pages.json
"""
import html, json, os
NAVY, GOLD, TERRA_D, MAROON, TINT = "#0B1530", "#B8924A", "#A0522D", "#8B3A2E", "#ECEFF4"
e = html.escape
def eyebrow(t): return f'<p style="margin:0 0 6px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:{TERRA_D};font-weight:700;">{e(t)}</p>'
def h2(t): return f'<h2 style="color:{NAVY};font-weight:800;margin:0 0 8px;">{e(t)}</h2>'
def h3(t): return f'<h3 style="color:{TERRA_D};font-weight:600;margin:28px 0 8px;padding-top:12px;border-top:1px solid {GOLD};">{e(t)}</h3>'
def p(t): return f'<p style="color:{NAVY};line-height:1.6;">{t}</p>'
def ul(items): return f'<ul style="color:{NAVY};line-height:1.7;">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def L(text, label=None): return f'<a href="{{{{L:{text}}}}}" target="_blank" rel="noopener">{e(label or text)}</a>'
def mail(a): return f'<a href="mailto:{a}">{a}</a>'
def ph(t): return f'<strong style="color:{MAROON};">[TO CONFIRM: {e(t)}]</strong>'
def table(cap, head, rows):
    th = "".join(f'<th scope="col" style="text-align:left;border-bottom:1px solid {NAVY};padding:8px;">{h}</th>' for h in head)
    tr = "".join("<tr>" + "".join((f'<th scope="row" style="text-align:left;padding:8px;border-bottom:1px solid {TINT};">{c}</th>' if i == 0 else f'<td style="padding:8px;border-bottom:1px solid {TINT};">{c}</td>') for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<table style="width:100%;border-collapse:collapse;color:{NAVY};"><caption style="text-align:left;font-weight:600;padding-bottom:6px;">{e(cap)}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'
EB = eyebrow("BIO 004 · Solano College information")
NT = f'<p style="color:{NAVY};font-style:italic;">Links to college websites open in a new tab.</p>'

pages = []
def add(title, body): pages.append({"title": title, "body": EB + body + NT})

add("Solano College mission and land acknowledgment",
    h2("Our college") + h3("Mission statement") +
    p("Solano Community College’s mission is to educate a culturally and academically diverse student population drawn from our local communities and beyond. We are committed to student learning and achievement and to helping our students achieve their educational, professional, and personal goals. Solano transforms students’ lives with undergraduate education, transfer courses, career-and-technical education, certificate programs, workforce development and training, basic-skills education, and lifelong-learning opportunities.") +
    h3("Land acknowledgment") +
    p("We should take a moment to acknowledge the land on which we are gathered. For thousands of years, this land has been the home of Patwin people. Today, there are three federally recognized Patwin tribes:") +
    ul(["Cachil DeHe Band of Wintun Indians of the Colusa Indian Community", "Kletsel Dehe Band of Wintun Indians", "Yocha Dehe Wintun Nation"]) +
    p("The Patwin people have remained committed to the stewardship of this land over many centuries. It has been cherished and protected, as elders have instructed the young through generations. We are honored and grateful to be here today on their traditional lands. Approved by Yocha Dehe Tribal Council (July 23, 2019)."))

add("Getting started in Canvas",
    h2("Getting started") +
    p("Start with the <strong>Start Here</strong> module: read the syllabus, open the course map, and look at How each week works. Then open the module for the current week.") +
    h3("New to Canvas?") +
    p("If you are new to Canvas, or new to online learning, check out the " + L("Canvas orientation", "Canvas Orientation course") + " for help using the tools in Canvas and tips for being successful in an online environment.") +
    h3("Preferred name") +
    p("You can ask the Office of Admissions and Records (OAR) to change how your name appears in Canvas. This won’t affect how your name appears on official documents, and you don't have to have your preferred name on an ID. Fill out the " + L("Change of Student Record Information form") + " and bring it to the OAR.") +
    h3("How we stay in touch") +
    p("How I contact you, how to reach me, my reply times and office hours are in the syllabus (Section 01, Instructor and contact) and on the Office hours and contact page in Start Here."))

add("Important college dates",
    h2("Important dates, Spring 2027") +
    p("For dates that apply to your section, look up the CRN in the Class Finder and click it. The college deadlines for this class:") +
    table("Spring 2027 add and drop deadlines", ["Deadline", "Date"], [
        ["Last day to drop a full-term class with a refund", ph("date")],
        ["Last day to add a class or drop without a “W”", ph("date")],
        ["Census date", ph("date")],
        ["Last day to drop with a “W”", ph("date")]]) +
    h3("What the deadlines mean") +
    ul(["<strong>Term:</strong> the term the CRN (section) belongs to. Fall and Spring semesters are 18 weeks with full-term deadlines. Summer sessions are 6 or 8 weeks with short-term deadlines.",
        "<strong>Last day to add a class:</strong> the last date you may enroll in a section. Once the section begins, you may only enroll with instructor permission and an add code.",
        "<strong>Last day to drop with a refund:</strong> the last date to drop and receive a refund of the enrollment fee, based on District policy.",
        "<strong>Last day to drop without a “W”:</strong> the last date to drop and receive neither a grade nor a “W” (withdrawal) on your record.",
        "<strong>Last day to drop with a “W”:</strong> the last date to drop and receive a “W” on your academic record. District policy allows a maximum of three withdrawals for a course.",
        "<strong>Census date:</strong> the date the District reports enrollment for state funding. You must be enrolled no later than the day before census."]) +
    h3("College holidays (no classes)") +
    ul(["January 18: Martin Luther King Jr. Day", "February 12: Lincoln Holiday", "February 15: Washington Holiday", "March 18: No classes", "April 5 to 9: Spring break"]) +
    p("Our class meets Mondays and Wednesdays, so the days we lose are January 18, February 15 and spring break. See the " + L("Academic Calendar for 2026-2027") + " for the full college calendar.") +
    h3("Course workload") +
    p("The college sets workload by the " + L("Carnegie Unit") + ": about two hours of work outside class for every hour in class. The syllabus explains what that means for this 5-unit course."))

add("Academic honesty",
    h2("Academic honesty") +
    p("My rules for this course, including the use of AI, are in the syllabus (Section 15, Academic integrity and the use of AI). The college definitions and policies are below.") +
    h3("Academic honesty") +
    p("Plagiarism, cheating, fabrication of work, knowingly being deceitful on any academic document or record, and/or assisting others in these actions are all considered examples of academic dishonesty. It is disregard for the property of others and a lack of respect for yourself, your teacher, and the teaching and learning process.") +
    h3("Plagiarism") +
    p("Plagiarism is using someone else's words or ideas and presenting them as your own, without giving credit to the original author. It counts as plagiarism whether or not you meant to do it. Examples:") +
    ul(["missing quotation marks or no citation", "presenting others' work or ideas as your own", "paraphrasing, or putting it in your own words, without giving credit to the original source", "relying too heavily on the words or ideas of others, even if you give credit"]) +
    p("Plagiarism often happens by accident, when students don't know the rules for citing sources. Accidental plagiarism is still academic dishonesty, and the consequences can be just as serious.") +
    h3("Consequences and policies") +
    p("The college has specific guidelines on plagiarism, academic dishonesty and consequences. Academic dishonesty can be grounds for expulsion at Solano College and at all other colleges and universities.") +
    ul([L("Board Policy on Academic Dishonesty"), L("Academic Honesty & Student Conduct Standards (Student Handbook)")]) +
    h3("Citing sources") +
    p("When in doubt, cite your source. Even if you rewrote something in your own words, the original idea belongs to someone else. The two styles used most at Solano are MLA and APA:") +
    ul(["MLA (Modern Language Association), used in the humanities: " + L("MLA Citation Style guide from the SCC Library"),
        "APA (American Psychological Association), used in the behavioral sciences and education: " + L("APA Citation Style guide from the SCC Library")]) +
    h3("Get help before you turn work in") +
    ul([L("The Library") + ": librarians can teach you how to find and cite sources, and the library chat can check your work.",
        L("The Academic Success & Tutoring Center (ASTC)") + ": tutors can review your work for accidental plagiarism, such as too many quotes or not enough of your own words.",
        "Your instructor: asking me is always a good idea."]))

add("Accessibility and inclusive learning",
    h2("Inclusive learning") +
    p("Your success in this class is important to me. We all learn differently. If any part of this course keeps you from learning or leaves you out, please tell me as soon as possible. Together we’ll develop strategies to meet both your needs and the requirements of the course.") +
    p("You are encouraged to visit the " + L("Accessibility Services Center") + " to find out how you could improve your learning. If you need official accommodations, you have a right to have them met. When viewing documents in this course, use a browser (such as Chrome) instead of the Canvas mobile app. The " + L("Academic Success & Tutoring Center") + " and other campus resources can also help."))

add("Technology, privacy and security",
    h2("Technology in this course") +
    p("This course uses the technologies below. For each one, you'll see what we use it for and where to learn how your information is handled. Contact me if you have questions or concerns about any tool.") +
    table("Technologies used in this course", ["Technology", "What we use it for", "Privacy information"], [
        ["Canvas", "Course pages, announcements, grades, messages", L("Canvas Privacy Policy")],
        ["Course website (GitHub Pages)", "Course map, Learning Guide, walkthroughs, worksheets and notes", ph("privacy note for the course website")],
        [ph("other tools, such as video or quiz tools"), ph("what it is for"), ph("privacy link")]]) +
    p("Some tools may collect information such as your name, email address and how you use the tool. To protect yourself:") +
    ul(["Use a strong, unique password for each account and turn on multi-factor authentication where it is offered.",
        "Don't share sensitive personal information (such as Social Security numbers, financial account numbers or health information) in posts, assignments or any course tool.",
        "Log out of shared or public computers.",
        "Report suspicious emails or messages that seem to come from the college or this course to " + mail("helpdesk@solano.edu") + "."]))

add("Technical help",
    h2("Getting technical help") +
    h3("Trouble with Canvas?") +
    p("Email the Solano Distance Education HelpDesk at " + mail("de@solano.edu") + ". Include your name, student ID number, course name and CRN, and a description of the problem. You can also call weekdays from 8 AM to 7 PM at (707) 864-7127. Instructure, the company that makes Canvas, also offers support at " + mail("support@instructure.com") + " or through " + L("live support", "live chat") + ".") +
    h3("Password reset") +
    p("For password resets, network or connection problems, email the IT HelpDesk at " + mail("helpdesk@solano.edu") + ". IT does not offer Canvas support and won't fix problems on your personal computer. If you're not sure who to ask, start with the DE HelpDesk; they will pass your issue along if needed.") +
    h3("Canvas questions and after-hours help") +
    p("The Canvas Guides answer most how-to questions. Instructure support is available 24/7 at " + mail("support@instructure.com") + " or through " + L("live support", "live chat") + "."))

def svc(name, lines): return h3(name) + ul(lines)
add("Student support services",
    h2("Campus support") +
    p("Solano has free help for food, housing, money, disability services, tutoring and counseling. Using it is a smart move, not a last resort.") +
    svc("Basic Needs Center", ["The " + L("Basic Needs Center") + " connects students who lack food, clothing, housing, technology, transportation, childcare or other essentials with college and community resources: a free food pantry and clothes closet, housing help and referrals, emergency assistance, and health and well-being support.",
        "Email: " + mail("Basic.needs@solano.edu"), "Phone: (707) 864-7261", "Location: Building 1400, Room 1409, Fairfield campus",
        "Hours: Monday to Thursday 10:00 am to 4:00 pm (in person or by appointment); Friday 10:00 am to 4:00 pm (remotely, by appointment)"]) +
    svc("Accessibility Services Center (ASC)", ["Phone: (707) 864-7136", "Email: " + mail("asc@solano.edu"), "Location: Room 407, Building 400", "Website: " + L("Accessibility Services Center")]) +
    svc("Admissions and Records", ["Phone: (707) 864-7171", "Email: " + mail("Admissions@Solano.edu"),
        "Window hours: Monday to Thursday 9:00 am to 4:00 pm; Friday 9:00 am to 2:00 pm",
        "Phone hours: Monday to Thursday 8:30 am to 4:30 pm; Friday 8:30 am to 3:30 pm", "Website: " + L("Admissions and Records")]) +
    svc("Financial Aid", ["Grants, fee waivers, work-study and help with federal and state applications, so you can afford your education.",
        "Phone: (707) 864-7103", "Email: " + mail("FinancialAid@Solano.edu"),
        "In person (Room 425): Monday to Thursday 8:30 am to 4:30 pm; Friday 8:30 am to 2:30 pm",
        "Phone and email: Monday to Thursday 8:30 am to 4:30 pm; Friday 8:30 am to 3:00 pm", "Website: " + L("financial aid", "Financial Aid")]) +
    svc("Academic Success and Tutoring Center (ASTC)", ["Faculty, staff and peer tutors who help you become a strong, independent learner.",
        "Phone: (707) 864-7000 ext. 7230", "Email: " + mail("ASTC@Solano.edu"), "Website: " + L("ASTC")]) +
    svc("Academic Counseling", ["Front desk: (707) 864-7101. Monday to Thursday 8:30 am to 4:30 pm; Friday 8:30 am to 3:00 pm.",
        "If you reach voicemail, leave your name, reason for calling, Solano ID number and a call-back number. Expect up to 2 business days for a reply.",
        "Schedule appointments through " + L("Academic Counseling") + "."]))

add("Course feedback",
    h2("Course feedback") +
    p("Course feedback is an important part of the learning process. Near the end of the term, you'll take a short survey about this course. Your answers help me improve the Canvas course for future semesters. Responses are anonymous, and only the instructor can see them.") +
    p("{{SURVEY}}"))

for pg in pages:
    assert "—" not in pg["body"]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "college-pages.json")
json.dump(pages, open(out, "w"), ensure_ascii=False)
print(len(pages), "pages", os.path.getsize(out), "bytes")
