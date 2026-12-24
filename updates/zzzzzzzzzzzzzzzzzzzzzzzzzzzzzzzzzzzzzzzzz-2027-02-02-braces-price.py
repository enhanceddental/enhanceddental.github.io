"""DRAFT release, planned for 2 Feb 2027 (roadmap task 16). Needs the 19 Jan release first.
Set DAY and the dates to the real publishing date and check the prices with the clinic before merging.
New page pair for the braces price search: price, monthly instalments, retainers and the full cost from start to finish.
The instalment table moves here from the braces page, so each search has one page. Published prices only, and nothing is said about
what the price includes beyond that. Idempotent; stops the build on a missing anchor."""
import sys, re
from guide_page_lib import Release, a, table, TEL

DAY, SLUG = "2027-02-02", "braces-cost"
r = Release(sys.argv[1], "braces-price", DAY)
SOURCES = [("https://www.nhs.uk/conditions/orthodontics/", "NHS – Braces"), ("https://archive.bos.org.uk/Portals/0/Public/docs/PILs/retainersapril2013.pdf", "British Orthodontic Society – Retainers (PDF)")]
MONTHLY = (("20,000", "6,000", "1,170", "780", "580"), ("27,500", "8,250", "1,600", "1,070", "800"), ("35,000", "10,500", "2,040", "1,360", "1,020"))

PAGES = {
 "": dict(
  title="سعر تقويم الأسنان بالتقسيط: من 20,000 جنيه | إنهانسد", date="2 فبراير 2027", h1="سعر تقويم الأسنان والتقسيط",
  desc="سعر تقويم الأسنان الثابت في إنهانسد، 6 أكتوبر: من 20,000 إلى 35,000 جنيه، 30% مقدم والباقي بدون فوائد. جدول القسط الشهري وسعر المثبّت.",
  lead="تقويم الأسنان الثابت في عيادة إنهانسد في 6 أكتوبر سعره من 20,000 إلى 35,000 جنيه حسب الحالة. بتدفع 30% مقدم، والباقي بيتقسم على مدة العلاج من غير فوائد. وبتاخد سعر حالتك مكتوبًا بعد الكشف والأشعة، قبل ما تبدأ.",
  parent=("orthodontics", "تقويم الأسنان"), who=("doctors", "الأطباء المعالجون: د. رامي محمد ود. عاصم شرباش، أخصائيا تقويم الأسنان"),
  glance=(("سعر التقويم الثابت", "من 20,000 إلى 35,000 جنيه"), ("نظام الدفع", "30% مقدم، والباقي على مدة العلاج بدون فوائد"), ("المثبّت بعد التقويم", "5,000 جنيه للفك الواحد"), ("الحجز", f"واتساب أو اتصال على {TEL}، من السبت للخميس من 2 لـ 10 مساءً")),
  body='<h2 id="instalments">القسط بيطلع كام في الشهر؟</h2><p>ده مثال تقريبي لو الباقي اتقسم بالتساوي على مدة العلاج (الأرقام بالجنيه):</p>' + table(("السعر", "المقدم", "12 شهر", "18 شهر", "24 شهر"), MONTHLY)
   + '<p>الأرقام للتوضيح. مدة علاجك وقسطك بيتكتبوا في خطتك بعد الكشف. والدفع كاش أو فيزا.</p>'
   + '<h2 id="total">التكلفة من أول كشف لحد المثبّت</h2><p>سعر التقويم مش آخر رقم هتدفعه. ودي الصورة كاملة علشان تحسبها من البداية:</p>'
   + table(("البند", "السعر"), (("الكشف مع الأشعة", "500 جنيه"), ("التقويم الثابت", "من 20,000 إلى 35,000 جنيه"), ("المثبّت بعد التقويم", "5,000 جنيه للفك، و10,000 جنيه للفكين"), ("المتابعة بعد التقويم", "500 جنيه كل 6 شهور"), ("<b>الإجمالي لو محتاج مثبّت للفكين، قبل المتابعة</b>", "<b>من 30,500 إلى 45,500 جنيه</b>")))
   + f'<p>لو سنانك محتاجة {a("cosmetic-fillings", "حشو")} أو {a("scaling-and-polishing", "تنظيف جير")} قبل التقويم، بيتحسبوا لوحدهم وبنقولك عليهم قبل ما تبدأ.</p>'
   + '<h2>إيه اللي بيحدد سعر حالتك؟</h2><ul><li><b>درجة الازدحام أو الفراغات:</b> الحركة الأكتر محتاجة وقت ومتابعات أكتر.</li><li><b>الإطباق:</b> تعديل طريقة قفل الفكين غير ترتيب السنان الأمامية بس.</li><li><b>مدة العلاج:</b> من كام شهر لحد حوالي سنتين، حسب الحالة.</li></ul>'
   + f'<h2>تقويم ثابت ولا شفاف؟</h2><p>{a("clear-aligners", "التقويم الشفاف")} سعره بيتحدد حسب الحالة بعد الكشف والأشعة، لأن عدد القوالب بيختلف من مريض للتاني. ولو محتار بينهم، شوف {a("clear-aligners-vs-braces", "الفرق بين التقويم الشفاف والثابت")}.</p>'
   + '<h2 id="retainers">المثبّت: ليه مهم وبكام؟</h2><p>بعد فك التقويم السنان بتميل ترجع لمكانها القديم، والمثبّت هو اللي بيحافظ على النتيجة. سعره 5,000 جنيه للفك الواحد.</p><ul><li><b>أنواعه:</b> متحرك بيتشال ويتركب، أو ثابت ورا السنان. أخصائي التقويم بيختار اللي يناسبك.</li><li><b>بيتلبس قد إيه؟</b> المثبّت المتحرك بيتلبس عادة سنة على الأقل، وبعدها جزء من الوقت لمدة طويلة علشان السنان متتحركش. وأخصائي التقويم بيحدد المواعيد لحالتك.</li><li><b>لو ضاع أو اتكسر:</b> كلّمنا بسرعة ومتستناش ميعاد المتابعة، لأن السنان ممكن تتحرك من غيره.</li><li><b>تنضيفه:</b> بفرشاة ناعمة ومية باردة، واحفظه في علبته. المية السخنة ممكن تغيّر شكله.</li></ul>'
   + '<h2>خمس أسئلة اسألها قبل ما تدفع المقدم</h2><ol><li>مين اللي هيعالجني، وهل هو أخصائي تقويم؟</li><li>السعر المكتوب شامل إيه بالظبط؟</li><li>المثبّت داخل السعر ولا بيتحسب لوحده؟</li><li>المدة المتوقعة كام، وإيه اللي بيحصل لو طولت؟</li><li>فيه فوائد أو مصاريف على التقسيط؟</li></ol><p>في إنهانسد المثبّت بيتحسب لوحده، والتقسيط من غير فوائد، والخطة بتتكتبلك قبل ما تبدأ.</p>',
  faq=[("سعر تقويم الأسنان كام في 6 أكتوبر؟", "في عيادة إنهانسد، التقويم الثابت من 20,000 إلى 35,000 جنيه حسب الحالة. وبتاخد سعر حالتك مكتوبًا بعد الكشف والأشعة."),
       ("ينفع أقسّط التقويم من غير فوائد؟", "أيوه. بتدفع 30% مقدم، والباقي بيتقسم على مدة العلاج من غير فوائد."),
       ("قسط التقويم كام في الشهر؟", "بيعتمد على السعر والمدة. مثلًا حالة بـ 20,000 جنيه على 18 شهر: مقدم 6,000 جنيه، وحوالي 780 جنيه في الشهر."),
       ("سعر المثبّت بعد التقويم كام؟", "5,000 جنيه للفك الواحد، يعني 10,000 جنيه للفكين. ومش داخل في سعر التقويم."),
       ("لو مالبستش المثبّت إيه اللي بيحصل؟", "السنان ممكن تتحرك تاني، وأحيانًا بتحتاج علاج جديد. علشان كده المثبّت جزء من العلاج مش إضافة."),
       ("سعر كشف التقويم كام؟", "الكشف مع الأشعة بـ 500 جنيه.")],
  nxt=[("orthodontics", "تقويم الأسنان: مناسب لمين وبيبدأ إزاي"), ("clear-aligners", "التقويم الشفاف"), ("clear-aligners-vs-braces", "التقويم الشفاف أم الثابت؟"), ("dental-prices", "كل الأسعار"), ("kids-dentistry", "دكتور أسنان أطفال في 6 أكتوبر")],
  link="سعر تقويم الأسنان والقسط الشهري",
  short=f'<h2 id="instalments">التقويم بكام في الشهر؟</h2><p>بتدفع 30% مقدم، والباقي بيتقسم على مدة العلاج من غير فوائد. مثلًا حالة بـ 20,000 جنيه على 18 شهر: مقدم 6,000 جنيه وحوالي 780 جنيه في الشهر. {a(SLUG, "جدول الأقساط وسعر المثبّت والتكلفة كاملة")}.</p>',
  row="القسط والمثبّت والمتابعة"),
 "en/": dict(
  title="Braces Cost and Instalments: From EGP 20,000 | Enhanced", date="2 February 2027", h1="Braces Cost and Instalments",
  desc="Fixed braces at Enhanced, 6th of October, cost EGP 20,000 to 35,000: 30% in advance, the rest with no interest. Monthly examples and retainer price.",
  lead="Fixed braces at Enhanced Dental Clinic in 6th of October cost EGP 20,000 to 35,000, depending on the case. You pay 30% in advance and the rest over the treatment, with no interest. You get your own price in writing after the examination and X-ray, before you start.",
  parent=("orthodontics", "Orthodontics (Braces)"), who=("doctors", "Who treats you: Dr. Ramy Mohamed and Dr. Assem Sharabash, orthodontists"),
  glance=(("Fixed braces", "EGP 20,000 to 35,000"), ("Payment", "30% in advance, the rest over the treatment, no interest"), ("Retainer after braces", "EGP 5,000 per jaw"), ("Book", f"WhatsApp or call {TEL}, open Sat–Thu 2–10 PM")),
  body='<h2 id="instalments">What is the monthly instalment?</h2><p>This is a rough example if the rest is split evenly over the treatment (in EGP):</p>' + table(("Price", "Deposit", "12 mo.", "18 mo.", "24 mo."), MONTHLY)
   + '<p>These figures are examples. Your treatment time and instalment are written in your plan after the check-up. You can pay in cash or by Visa.</p>'
   + '<h2 id="total">The full cost, from check-up to retainer</h2><p>The price of the braces is not the last amount you pay. Here is the whole picture, so you can plan from the start:</p>'
   + table(("Item", "Price"), (("Check-up with X-ray", "EGP 500"), ("Fixed braces", "EGP 20,000 to 35,000"), ("Retainer after braces", "EGP 5,000 per jaw, EGP 10,000 for both"), ("Follow-up after braces", "EGP 500 every 6 months"), ("<b>Total with retainers for both jaws, before follow-ups</b>", "<b>EGP 30,500 to 45,500</b>")))
   + f'<p>If your teeth need a {a("cosmetic-fillings", "filling")} or {a("scaling-and-polishing", "scaling")} before braces, that is priced separately and we tell you before you start.</p>'
   + '<h2>What decides your price?</h2><ul><li><b>Crowding or gaps:</b> more movement needs more time and more visits.</li><li><b>Your bite:</b> correcting how the jaws meet is more work than straightening the front teeth alone.</li><li><b>Treatment time:</b> several months up to about two years, depending on the case.</li></ul>'
   + f'<h2>Fixed braces or clear aligners?</h2><p>The price of {a("clear-aligners", "clear aligners")} depends on the case and is given after the examination and X-rays, because the number of aligners differs from one patient to another. If you are choosing between them, see {a("clear-aligners-vs-braces", "the differences between aligners and braces")}.</p>'
   + '<h2 id="retainers">Retainers: why they matter and what they cost</h2><p>Once braces come off, teeth tend to drift back. The retainer keeps the result. It costs EGP 5,000 per jaw.</p><ul><li><b>Types:</b> removable, or fixed behind the teeth. The orthodontist chooses what suits you.</li><li><b>How long to wear it:</b> a removable retainer is usually worn for at least a year, then part-time for the long term to keep teeth from moving. Your orthodontist sets the schedule for your case.</li><li><b>If it is lost or broken:</b> contact us soon rather than waiting for your next review, because teeth can move without it.</li><li><b>Cleaning:</b> use a soft brush and cold water, and keep it in its case. Hot water can change its shape.</li></ul>'
   + '<h2>Five questions to ask before you pay a deposit</h2><ol><li>Who will treat me, and are they a specialist orthodontist?</li><li>What exactly does the written price include?</li><li>Is the retainer included or priced separately?</li><li>How long should it take, and what happens if it takes longer?</li><li>Are there any interest or fees on the instalments?</li></ol><p>At Enhanced the retainer is priced separately, instalments carry no interest, and you get the plan in writing before you start.</p>',
  faq=[("How much do braces cost in 6th of October?", "At Enhanced Dental Clinic, fixed braces cost EGP 20,000 to 35,000, depending on the case. You get your price in writing after the examination and X-ray."),
       ("Can I pay for braces in instalments without interest?", "Yes. You pay 30% in advance and the rest is split over the treatment, with no interest."),
       ("How much are braces per month?", "It depends on the price and the treatment time. For example, a EGP 20,000 case over 18 months is EGP 6,000 in advance and about EGP 780 a month."),
       ("How much is a retainer after braces?", "EGP 5,000 per jaw, so EGP 10,000 for both. It is not included in the price of the braces."),
       ("What happens if I don't wear my retainer?", "Teeth can move again, and sometimes need new treatment. That is why the retainer is part of the treatment, not an extra."),
       ("How much is the first orthodontic check-up?", "The check-up with X-ray is EGP 500.")],
  nxt=[("orthodontics", "Braces: who they suit and how treatment starts"), ("clear-aligners", "Clear aligners"), ("clear-aligners-vs-braces", "Clear aligners or braces?"), ("dental-prices", "All prices"), ("kids-dentistry", "Children's dentist in 6th of October")],
  link="Braces cost and monthly instalments",
  short=f'<h2 id="instalments">What do braces cost per month?</h2><p>You pay 30% in advance and the rest over the treatment, with no interest. For example, a EGP 20,000 case over 18 months is EGP 6,000 in advance and about EGP 780 a month. {a(SLUG, "See the instalment table, retainer price and full cost")}.</p>',
  row="Instalments, retainer and follow-up"),
}

for pre, e in PAGES.items():
    r.page(pre, SLUG, dict(e, sources=SOURCES, image="braces-brackets-smile", aside_from="orthodontics"))
    p = f"{pre}orthodontics.html"; s = r.read(p)
    if f'href="{SLUG}.html"' not in s:
        s = r.sub1(r'<h2 id="instalments">.*?<div class="table-wrap">.*?</div><p>.*?</p>', e["short"], s, p + " instalment table")
        s = r.sub1(r'\(<a href="dental-prices\.html"[^>]*>[^<]*</a>\)', f'({a(SLUG, e["link"])})', s, p + " price fact")
        r.write(p, s)
    p = f"{pre}dental-prices.html"; s = r.read(p)
    r.must(e["row"] in s, f"{p}: publish the 19 Jan release first")
    r.write(p, s.replace(a("orthodontics", e["row"]), a(SLUG, e["row"])))
    r.link(pre, SLUG, e["link"], ("clear-aligners", "clear-aligners-vs-braces", "kids-dentistry", "general-dentistry"))
r.register(SLUG, "orthodontics", [("en/", PAGES["en/"]["h1"], PAGES["en/"]["desc"]), ("", PAGES[""]["h1"], PAGES[""]["desc"])])
print("braces-price: page pair added")
