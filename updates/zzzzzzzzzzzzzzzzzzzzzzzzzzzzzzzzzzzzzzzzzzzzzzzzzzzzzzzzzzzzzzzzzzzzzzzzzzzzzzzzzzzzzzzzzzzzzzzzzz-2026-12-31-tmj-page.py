"""Dr. Ahmed, 29 Dec 2026: "2 yes treats it" (TMJ, asked about Dr. Mahmoud Atef). Jaw joint searches are a different question from night guards,
so they get one page pair: tmj-treatment-6-october. Claimed: Dr. Mahmoud Atef treats jaw joint problems, examines first, plan depends on the cause;
night guards and splints are made here. No injection, surgery, result or treatment price is claimed. Stops the build on a missing anchor."""
import sys, re, pathlib, urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from guide_page_lib import Release, TEL, SITE, a, table

r = Release(sys.argv[1], "tmj-page", "2026-12-31")
SLUG, NG, OPT = "tmj-treatment-6-october", "night-guard-bruxism-6-october", "jaw-joint"
NHS = ("https://www.nhs.uk/conditions/temporomandibular-disorder-tmd/", "NHS – Temporomandibular disorder (TMD)")
GOLD = 'style="color:var(--gold)"'

AR = dict(
 title="علاج مفصل الفك (TMJ) في 6 أكتوبر | Enhanced",
 h1="علاج مفصل الفك في 6 أكتوبر",
 parent=("general-dentistry", "طب الأسنان العام"),
 who=("dr-mahmoud-atef", "مين بيعالجك: د. محمود عاطف، جراح الوجه والفكين"),
 desc="وجع أو طقطقة في الفك؟ د. محمود عاطف، جراح الوجه والفكين، بيعالج مشاكل مفصل الفك في عيادة إنهانسد، 6 أكتوبر: الأعراض والكشف وإمتى تكشف بسرعة.",
 lead="وجع قدام الودن، طقطقة وإنت بتفتح بقك، أو فك بيتعب مع المضغ: ممكن تكون مشكلة في مفصل الفك (TMJ). في عيادة إنهانسد في 6 أكتوبر، د. محمود عاطف، جراح الوجه والفكين، بيعالج مشاكل مفصل الفك. بيبدأ بكشف على الفك والعضة والسنان علشان يعرف السبب، والعلاج بيتحدد على أساسه.",
 glance=(("الطبيب", "د. محمود عاطف، جراح الوجه والفكين (ماجستير جراحة الوجه والفكين، جامعة MSA)"), ("السعر", "الكشف مع الأشعة 500 جنيه، وتكلفة العلاج حسب السبب"),
         ("العنوان", "ويست جيت بيزنس هب، الدور الثاني، عيادة 317، الحي الأول، 6 أكتوبر"), ("الحجز", f"واتساب أو اتصال على {TEL}، من السبت للخميس من 2 لـ 10 مساءً")),
 body="<h2 id=\"what\">يعني إيه مشكلة في مفصل الفك؟</h2><p>مفصل الفك هو اللي بيوصل الفك السفلي بالراس قدام كل ودن. لما المفصل أو العضلات اللي حواليه يتعبوا، ممكن تحس بوجع أو صعوبة في الحركة. من الأسباب المعروفة: الجز على السنان، وتآكل المفصل، وخبطة في الوش أو الراس، والتوتر، وعضة مش مظبوطة.</p>"
  "<h2 id=\"signs\">الأعراض</h2><ul><li>وجع حوالين الفك أو الودن أو الصدغ.</li><li>طقطقة أو صوت احتكاك مع حركة الفك.</li><li>صداع حوالين الصدغين.</li><li>صعوبة في فتح البق على الآخر.</li><li>الفك بيعلّق.</li></ul>"
  "<p>الأعراض دي ليها أسباب كتير، ومنها حاجات مش من المفصل، زي وجع ضرس. علشان كده الكشف قبل أي قرار.</p>"
  "<h2 id=\"visit\">الكشف بيمشي إزاي؟</h2><ol><li>بنسألك الوجع بدأ إمتى، وبيزيد مع إيه، وهل بتجز على سنانك.</li><li>د. محمود بيكشف على حركة الفك والعضلات والعضة والسنان.</li><li>أشعة لو محتاجين.</li><li>بيشرحلك السبب المحتمل وخطة العلاج، والتكلفة قبل ما نبدأ.</li></ol>"
  "<h2 id=\"home\">لحد ميعاد الكشف</h2>" + table(("اعمل", "ابعد عن"), (("أكل طري", "اللبان وقضم الضوافر وعض الأقلام"), ("كمادة دافية أو ساقعة ملفوفة في قماش على الفك", "فتح البق على الآخر وقت التثاؤب"), ("سيب سنانك بعيدة عن بعض وإنت مش بتاكل", "الضغط على السنان")))
  + "<h2 id=\"urgent\">إمتى تكشف بسرعة؟</h2><p>لو مش قادر تاكل أو تشرب، أو فكك علّق أو مش قادر تفتح بقك، أو عندك صداع شديد بيتكرر أو مشكلة في النظر، اطلب كشف طبي بسرعة ومتستناش ميعاد عادي.</p>"
  "<h2 id=\"guard\">النايت جارد والجبيرة</h2><p>لو الجز على السنان من أسباب المشكلة، ممكن الدكتور ينصح بـ " + a(NG, "نايت جارد أو جبيرة إطباقية") + ". مش كل وجع فك محتاجها.</p>",
 faq=[("مين بيعالج مفصل الفك في 6 أكتوبر؟", "في عيادة إنهانسد، د. محمود عاطف، جراح الوجه والفكين، بيعالج مشاكل مفصل الفك. العيادة في ويست جيت بيزنس هب، الحي الأول، 6 أكتوبر."),
      ("طقطقة الفك خطيرة؟", "مش دايمًا، لكن لو معاها وجع أو صعوبة في فتح البق أو الفك بيعلّق، محتاج كشف. ولو الفك علّق أو مش قادر تاكل، اطلب كشف طبي بسرعة."),
      ("علاج مفصل الفك بكام؟", "الكشف مع الأشعة 500 جنيه. تكلفة العلاج بتختلف حسب السبب، وبتاخدها قبل ما نبدأ."),
      ("هل النايت جارد بيعالج مفصل الفك؟", "النايت جارد بيحمي السنان من الجز، وممكن يخفف الضغط على الفك لو الجز هو السبب، لكنه مش علاج لكل مشاكل المفصل. الكشف بيحدد السبب."),
      ("وجع الودن ممكن يكون من الفك؟", "أيوه ممكن، لأن المفصل قدام الودن على طول. بس وجع الودن له أسباب تانية، فلو معاه سخونية أو إفرازات شوف دكتور أنف وأذن.")],
 nxt=[(NG, "نايت جارد للجز على الأسنان"), ("dr-mahmoud-atef", "د. محمود عاطف"), ("dental-terms", "قاموس مصطلحات الأسنان"), ("dental-prices", "أسعار علاج الأسنان")],
 link="علاج مفصل الفك (TMJ)", msg="أهلًا، عايز أحجز ميعاد – مفصل الفك", date="31 ديسمبر 2026")

EN = dict(
 title="TMJ Treatment in 6th of October | Enhanced Dental",
 h1="TMJ (Jaw Joint) Treatment in 6th of October",
 parent=("general-dentistry", "General Dentistry"),
 who=("dr-mahmoud-atef", "Who treats you: Dr. Mahmoud Atef, maxillofacial surgeon"),
 desc="Jaw pain or clicking? Dr. Mahmoud Atef, maxillofacial surgeon, treats TMJ problems at Enhanced in 6th of October: symptoms, examination and when to go fast.",
 lead="Pain in front of the ear, clicking when you open your mouth, or a jaw that tires when you chew can be a jaw joint (TMJ) problem. At Enhanced Dental Clinic in 6th of October, Dr. Mahmoud Atef, maxillofacial surgeon, treats jaw joint problems. He starts by examining your jaw, bite and teeth to find the cause, and the treatment plan follows from it.",
 glance=(("Dentist", "Dr. Mahmoud Atef, maxillofacial surgeon (master's in maxillofacial surgery, MSA University)"), ("Price", "Check-up with X-ray EGP 500; treatment cost depends on the cause"),
         ("Where", "Westgate Business Hub, 2nd floor, Clinic 317, 1st District, 6th of October"), ("Book", f"WhatsApp or call {TEL}, open Sat–Thu 2–10 PM")),
 body="<h2 id=\"what\">What is a TMJ problem?</h2><p>The jaw joint connects your lower jaw to your skull, just in front of each ear. When the joint or the muscles around it are strained, moving the jaw can hurt or feel restricted. Known causes include teeth grinding, wear of the joint, a blow to the head or face, stress and an uneven bite.</p>"
  "<h2 id=\"signs\">Symptoms</h2><ul><li>Pain around the jaw, ear or temple.</li><li>Clicking, popping or grating when the jaw moves.</li><li>Headaches around the temples.</li><li>Difficulty opening your mouth fully.</li><li>The jaw locking.</li></ul>"
  "<p>These symptoms have many causes, some of them outside the joint, such as toothache. That is why the examination comes first.</p>"
  "<h2 id=\"visit\">The examination</h2><ol><li>We ask when the pain started, what makes it worse and whether you grind your teeth.</li><li>Dr. Mahmoud examines your jaw movement, muscles, bite and teeth.</li><li>An X-ray if needed.</li><li>He explains the likely cause, the plan and its cost before anything starts.</li></ol>"
  "<h2 id=\"home\">Until your appointment</h2>" + table(("Do", "Avoid"), (("Eat soft food", "Chewing gum, nail-biting and chewing pens"), ("Hold a warm or cold pack, wrapped in cloth, to the jaw", "Yawning very wide"), ("Keep your teeth apart when you are not eating", "Clenching")))
  + "<h2 id=\"urgent\">When to seek help quickly</h2><p>If you can't eat or drink, your jaw locks or you can't open your mouth, or you have frequent severe headaches or problems with your vision, get medical help quickly. Don't wait for a routine appointment.</p>"
  "<h2 id=\"guard\">Night guards and splints</h2><p>If grinding is part of the problem, the dentist may suggest a " + a(NG, "night guard or occlusal splint") + ". Not every painful jaw needs one.</p>",
 faq=[("Who treats TMJ problems in 6th of October?", "At Enhanced Dental Clinic, Dr. Mahmoud Atef, maxillofacial surgeon, treats jaw joint problems. The clinic is at Westgate Business Hub, 1st District, 6th of October."),
      ("Is a clicking jaw serious?", "Not always. If it comes with pain, difficulty opening or locking, have it examined. If your jaw is locked or you can't eat, get medical help quickly."),
      ("How much does TMJ treatment cost?", "A check-up with X-ray is EGP 500. The cost of treatment depends on the cause, and you are told it before we start."),
      ("Does a night guard cure TMJ pain?", "A night guard protects teeth from grinding and may ease pressure on the jaw if grinding is the cause, but it does not treat every joint problem. The examination finds the cause."),
      ("Can ear pain come from the jaw?", "Yes, it can, because the joint sits just in front of the ear. Ear pain has other causes too, so with fever or discharge, see an ear, nose and throat doctor.")],
 nxt=[(NG, "Night guards for teeth grinding"), ("dr-mahmoud-atef", "Dr. Mahmoud Atef"), ("dental-terms", "Dental terms explained"), ("dental-prices", "Dental prices")],
 link="TMJ (jaw joint) treatment", msg="Hello, I'd like to book an appointment – jaw joint (TMJ)", date="31 December 2026")


def put(path, old, new, count=1):
    s = r.read(path)
    if new in s: return
    r.must(s.count(old) == count, f"{path}: expected {count} of '{old[:60]}', found {s.count(old)}"); r.write(path, s.replace(old, new))


for pre, e in (("", AR), ("en/", EN)):
    path = f"{pre}{SLUG}.html"
    r.page(pre, SLUG, dict(e, sources=[NHS], image="clinic-treatment", aside_from="broken-tooth"))
    s = r.read(path)
    s = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*(")', r"\g<1>https://enhanceddentalclinic.com/assets/img/clinic-treatment.jpg\2", s)
    s = re.sub(r'(wa\.me/201033522085\?text=)[^"]*', lambda m: m[1] + urllib.parse.quote(e["msg"], safe=""), s)
    s = re.sub(r'href="book\.html(#[a-z-]+)?"', f'href="book.html#{OPT}"', s)
    aside = re.search(r"<aside.*?</aside>", s, re.S)
    alt = "غرفة العلاج في عيادة إنهانسد لطب الأسنان، 6 أكتوبر" if not pre else "Treatment room at Enhanced Dental Clinic, 6th of October"
    if aside: s = s.replace(aside[0], re.sub(r'alt="[^"]*"', f'alt="{alt}"', aside[0], count=1))
    r.write(path, s)
    for page in ("general-dentistry", NG, "dr-mahmoud-atef"):
        s = r.read(f"{pre}{page}.html")
        if f'href="{SLUG}.html"' in s: continue
        head = f"<h2>{'اقرأ أيضًا' if not pre else ('Read next')}</h2><ul>"
        put(f"{pre}{page}.html", head, f'{head}<li><a href="{SLUG}.html">{e["link"]}</a></li>')
    # night guard page: its jaw pain section points to the new page
    s = r.read(f"{pre}{NG}.html")
    note = f'<p>{a(SLUG, "علاج مفصل الفك مع د. محمود عاطف" if not pre else "TMJ treatment with Dr. Mahmoud Atef")}</p>'
    if note not in s:
        anchor = '<h2 id="steps">'; r.must(s.count(anchor) == 1, f"{pre}{NG}: steps heading not found"); r.write(f"{pre}{NG}.html", s.replace(anchor, note + anchor))
    put(f"{pre}dr-mahmoud-atef.html", f'href="{NG}.html#jaw-pain"', f'href="{SLUG}.html"')
    s = r.read(f"{pre}dental-terms.html"); i = s.index('<h3 id="tmd">'); j = s.index("</p>", i)
    r.write(f"{pre}dental-terms.html", s[:i] + s[i:j].replace(f'href="{NG}.html#jaw-pain"', f'href="{SLUG}.html"') + s[j:])
    gum = f'<li><a href="gum-treatment.html" {GOLD}>'
    s = r.read(f"{pre}treatments.html")
    if f'href="{SLUG}.html"' not in s.split("<footer")[0]:
        r.must(s.count(gum) >= 1, f"{pre}treatments: list not found"); r.write(f"{pre}treatments.html", s.replace(gum, f'<li>{a(SLUG, e["link"])}</li>{gum}', 1))
    s = r.read(f"{pre}book.html")
    if f'value="{OPT}"' not in s:
        put(f"{pre}book.html", '<option value="general-dentistry">', f'<option value="{OPT}">{"مشاكل مفصل الفك" if not pre else "Jaw joint (TMJ) problem"}</option><option value="general-dentistry">')
    # home answer: the night guard and the jaw joint each get their own link
    s = r.read(f"{pre}index.html")
    old_words = "واقي الأسنان الليلي ومفصل الفك" if not pre else "night guards and jaw joint (TMJ) care"
    old = f'<a href="{NG}.html" {GOLD}>{old_words}</a>'
    new = (f'<a href="{NG}.html" {GOLD}>واقي الأسنان الليلي</a> و<a href="{SLUG}.html" {GOLD}>علاج مفصل الفك</a>' if not pre
           else f'<a href="{NG}.html" {GOLD}>night guards</a>, <a href="{SLUG}.html" {GOLD}>jaw joint (TMJ) care</a>')
    if f'href="{SLUG}.html"' not in s:
        r.must(s.count(old) == 1, f"{pre}index: treatments answer not found"); r.write(f"{pre}index.html", s.replace(old, new))

r.register(SLUG, NG, [("en/", EN["h1"], EN["desc"]), ("", AR["h1"], AR["desc"])])
s = r.read("sitemap-new.xml")
if SLUG not in s:
    r.write("sitemap-new.xml", s.replace("</urlset>", "".join(f"<url><loc>{SITE}{pre}{SLUG}.html</loc><lastmod>2026-12-31</lastmod></url>\n" for pre in ("", "en/")) + "</urlset>"))
print("tmj-page: page pair live")
