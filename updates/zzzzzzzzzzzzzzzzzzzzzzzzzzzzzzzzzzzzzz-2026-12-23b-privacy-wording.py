"""Privacy wording approved by Dr. Ahmed on 23 Dec 2026: describe website tracking.

Safe to run more than once. Stops the deploy if the text it replaces has changed.
"""
import pathlib
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")


def edit(name, swaps):
    p = root / name
    s = t = p.read_text(encoding="utf-8")
    for old, new in swaps:
        if new in t:
            continue
        if t.count(old) != 1:
            sys.exit("privacy-wording: expected text not found once in %s: %s" % (name, old[:60]))
        t = t.replace(old, new)
    if t != s:
        p.write_text(t, encoding="utf-8")
        print("privacy-wording: updated", name)


edit("en/book.html", [(
    "This site doesn&#x27;t store your details. Your message goes straight to the clinic&#x27;s WhatsApp.",
    "This site doesn&#x27;t store your details. They open in WhatsApp for you to send to the clinic. We use Google and Meta tools to count visits and clicks, not the details you type here.",
)])
edit("book.html", [(
    "الموقع مش بيحتفظ بأي بيانات. رسالتك بتروح مباشرة على واتساب العيادة.",
    "الموقع ده مش بيحفظ بياناتك. البيانات بتتفتح في واتساب عشان تبعتها للعيادة بنفسك. بنستخدم أدوات جوجل وميتا لحساب الزيارات والضغطات، مش البيانات اللي بتكتبها هنا.",
)])
edit("privacy.html", [
    ("آخر تحديث: 29 نوفمبر 2026", "آخر تحديث: 23 ديسمبر 2026"),
    ("Last updated: 29 November 2026", "Last updated: 23 December 2026"),
    ("  <h2>مدة الاحتفاظ بالبيانات</h2>",
     "  <h2>تتبع استخدام الموقع</h2>\n"
     "  <p>يستخدم موقعنا <span class=\"ltr\">Google Analytics</span> و<span class=\"ltr\">Meta Pixel</span> لقياس الزيارات والصفحات التي تتم مشاهدتها والنقرات على روابط الاتصال وواتساب والحجز. قد تستخدم هذه الأدوات ملفات تعريف الارتباط وتعالج البيانات خارج مصر. وقد تشير الصفحات التي تشاهدها إلى العلاج الذي تهتم به. ولا نرسل إليها البيانات التي تكتبها في نموذج الحجز.</p>\n\n"
     "  <h2>مدة الاحتفاظ بالبيانات</h2>"),
    ("    <h2>Retention</h2>",
     "    <h2>Website tracking</h2>\n"
     "    <p>Our website uses Google Analytics and the Meta Pixel to measure visits, the pages viewed, and clicks on our call, WhatsApp and booking links. These tools may use cookies and process data outside Egypt. The pages you view may indicate the treatment you are interested in. We do not send them the details you enter in the booking form.</p>\n"
     "    <h2>Retention</h2>"),
])
