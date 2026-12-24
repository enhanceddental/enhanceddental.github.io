"""DRAFT release, planned for 2 Mar 2027 (roadmap task 16). DO NOT PUBLISH before Dr. Fatma Hesham has read and approved both pages.
She should confirm that the clinic offers each treatment named here (pulp treatment, metal crowns, space maintainers).
Set DAY and the dates to the real publishing date. The page doesn't claim a medical review; add one only once it has happened.
Idempotent; stops the build on a missing anchor."""
import sys
from guide_page_lib import Release, a, table, TEL

DAY, SLUG = "2027-03-02", "baby-tooth-decay"
r = Release(sys.argv[1], "baby-tooth-decay", DAY)
SOURCES = [("https://www.nhs.uk/conditions/tooth-decay/", "NHS – Tooth decay"), ("https://www.nhs.uk/live-well/healthy-body/taking-care-of-childrens-teeth/", "NHS – Taking care of children's teeth"),
           ("https://guysandstthomas.nhs.uk/health-information/dental-decay-treatment-children", "Guy's and St Thomas' NHS – Treating decay in children")]
PAGES = {
 "": dict(
  title="تسوس الأسنان اللبنية: علاج ولا خلع ولا نسيبها تقع؟ | إنهانسد", date="2 مارس 2027", h1="تسوس الأسنان اللبنية عند الأطفال",
  desc="سنان طفلك اللبنية فيها تسوس؟ علاماته، وإمتى يكفي حشو، وإمتى تحتاج علاج عصب أو طربوش أو خلع، وإيه اللي محتاج كشف بسرعة.",
  lead="تسوس السنان اللبنية غالبًا محتاج علاج، حتى لو السنة هتقع بعدين. ممكن تفضل في بق طفلك سنين، والتسوس فيها بيكبر ويسبب ألم أو خراج، وممكن يأثر على السن الدايمة اللي تحتها. ولو اتكشف بدري، غالبًا بيكفي حشو بسيط أو فلورايد.",
  parent=("kids-dentistry", "أسنان الأطفال"), who=("dr-fatma-hesham", "الطبيبة المعالجة: د. فاطمة هشام، طبيبة أسنان أطفال"),
  glance=(("السعر", "الكشف 500 جنيه، شامل الأشعة لو طفلك محتاجها، وسعر العلاج مكتوب قبل ما نبدأ"), ("إمتى تحجز؟", "أول ما تلاحظ بقعة أو حفرة أو ألم، من غير ما تستنى"), ("الطبيبة", a("dr-fatma-hesham", "د. فاطمة هشام")), ("الحجز", f"واتساب أو اتصال على {TEL}، من السبت للخميس من 2 لـ 10 مساءً")),
  body='<h2 id="urgent">إمتى الموضوع عاجل؟</h2><p>كلّمنا في نفس اليوم لو عند طفلك ألم بيصحّيه من النوم، أو ورم أو حباية في اللثة جنب السنة، أو سنة مسوسة اتكسرت وبتوجعه.</p><p><b>روح طوارئ المستشفى فورًا</b> لو فيه ورم في الوش بيزيد أو قريب من العين أو تحت الفك، أو حرارة عالية مع الورم، أو صعوبة في التنفس أو البلع أو فتح البق.</p>'
   + '<h2 id="signs">علامات التسوس في السنان اللبنية</h2><ul><li>بقعة بيضا طباشيري قريبة من اللثة، ودي ممكن تكون أول علامة.</li><li>بقعة بني أو سودا، أو حفرة في السنة.</li><li>ألم مع السكريات أو المية الساقعة أو السخنة.</li><li>طفلك بيمضغ على ناحية واحدة، أو بيرفض أكل كان بيحبه.</li></ul><p>التسوس في أوله ممكن ميوجعش خالص، علشان كده المتابعة مهمة حتى لو طفلك مش بيشتكي. ومش كل بقعة تسوس، والكشف هو اللي بيفرّق.</p>'
   + '<h2 id="treatment">علاج تسوس الأسنان اللبنية حسب المرحلة</h2>'
   + table(("المرحلة", "العلاج اللي ممكن يناسبها"), (("بقعة بيضا من غير حفرة", "فلورايد موضعي، وتعديل التفريش والأكل، ومتابعة"), ("حفرة صغيرة", "حشو بلون السن"), ("تسوس كبير في ضرس لبني", "ممكن يحتاج طربوش يحميه، لأن الحشو الكبير بيقع أسهل"), ("التسوس وصل للعصب", "علاج عصب للسنة اللبنية لو حالتها تسمح، أو خلعها"), ("خراج أو سنة متنفعش تتعالج", "غالبًا خلع، وبعده بنشوف محتاج حافظ مسافة ولا لأ")))
   + '<p>القرار بيعتمد على عمر طفلك، وقد إيه فاضل على وقوع السنة، وعمق التسوس. لو السنة قربت تقع ومفيش ألم، ممكن المتابعة تكفي.</p>'
   + '<h2 id="extraction">إمتى نخلع السنة اللبنية؟ وهل ده يضر؟</h2><p>الخلع بيكون اختيار لما السنة متنفعش تترمم أو الالتهاب بيتكرر. السنة اللبنية بتحجز مكان السنة الدايمة، فلو اتخلعت بدري السنان اللي جنبها ممكن تميل على المكان. علشان كده بعض الأطفال بيحتاجوا حافظ مسافة، ود. فاطمة بتقولك لو طفلك منهم.</p>'
   + '<h2 id="until">لحد ميعاد الكشف</h2><ul><li>اديله مسكّن مناسب لسنه ووزنه، حسب كلام الصيدلي أو الطبيب. الأسبرين مش مناسب للأطفال.</li><li>متحطش أي مسكّن أو قرنفل أو كحول على اللثة.</li><li>فرّش سنانه براحة، حتى حوالين السنة المسوسة.</li><li>قلّل السكريات والأكل اللي بيلزق.</li><li>متبدأش مضاد حيوي من نفسك. مش بيعالج التسوس، والطبيبة بتقرر لو طفلك محتاجه.</li></ul>'
   + '<h2 id="prevention">إزاي تمنع التسوس في باقي السنان؟</h2><ul><li>فرّش سنان طفلك مرتين في اليوم بمعجون فلورايد: مسحة خفيفة تحت 3 سنين، وحجم حبة البازلاء من 3 لـ 6 سنين.</li><li>آخر حاجة قبل النوم تكون التفريش، ومن غير رضّاعة لبن أو عصير في السرير.</li><li>خلّي الحلويات والعصير مع الوجبات مش بينها.</li><li>فلورايد موضعي مرتين في السنة على الأقل من سن 3 سنين.</li><li>أول زيارة لطبيب الأسنان مع أول سنان تطلع، أو قبل ما يكمّل سنة.</li></ul>',
  faq=[("السنان اللبنية المسوسة تتعالج ولا نسيبها تقع؟", "غالبًا تتعالج. السنة ممكن تفضل سنين، والتسوس فيها ممكن يسبب ألم وخراج ويأثر على السنة الدايمة. لو السنة قربت تقع ومفيش ألم، ممكن الطبيبة تكتفي بالمتابعة."),
       ("هل تسوس الأسنان اللبنية بيأثر على الأسنان الدائمة؟", "ممكن. الالتهاب اللي بيوصل لجذر السنة اللبنية قريب من السنة الدايمة اللي بتتكوّن تحتها، والخلع البدري ممكن يقلل المكان اللي هتطلع فيه."),
       ("ينفع حشو عصب لسنة لبنية؟", "في بعض الحالات أيوه، لو التسوس وصل للعصب والسنة ينفع تترمم ولسه بدري على وقوعها. الطبيبة بتحدد ده بعد الكشف، وبالأشعة لو طفلك محتاجها."),
       ("حشو الأسنان اللبنية بيوجع؟", "الطبيبة بتشرح كل خطوة لطفلك، وبتستخدم بنج موضعي لو العلاج محتاجه. الحشو الصغير أحيانًا مش بيحتاج بنج. وبعد البنج خلي بالك إنه ميعضّش شفته لحد ما الإحساس يرجع."),
       ("التسوس بيظهر من سن كام؟", "ممكن يبدأ من أول ما السنان تطلع. علشان كده أول زيارة بتكون مع أول سنان، أو قبل ما طفلك يكمّل سنة."),
       ("كشف أسنان الأطفال بكام؟", "الكشف في عيادة إنهانسد بـ 500 جنيه، شامل الأشعة لو طفلك محتاجها. وسعر العلاج بتعرفه مكتوبًا قبل ما نبدأ.")],
  nxt=[("kids-dentistry", "دكتور أسنان أطفال في 6 أكتوبر"), ("dr-fatma-hesham", "د. فاطمة هشام، طبيبة أسنان أطفال"), ("is-it-a-dental-emergency", "دي طوارئ أسنان ولا تستنى؟"), ("toothache-at-night", "ضرسي بيوجعني بالليل: أعمل إيه؟"), ("emergency-dental-care", "طوارئ أسنان")],
  link="تسوس الأسنان اللبنية: علاج ولا خلع ولا نسيبها تقع؟", more="التفاصيل: علاج تسوس الأسنان اللبنية حسب المرحلة"),
 "en/": dict(
  title="Baby Tooth Decay: Treat, Remove or Wait? | Enhanced Dental Clinic", date="2 March 2027", h1="Tooth Decay in Baby Teeth",
  desc="Decay in your child's baby teeth? The signs, when a filling is enough, when a crown, nerve treatment or removal is needed, and what is urgent.",
  lead="Decay in a baby tooth usually needs treatment, even though the tooth will fall out one day. It can stay in your child's mouth for years, and decay keeps growing: it can cause pain or an abscess and may affect the permanent tooth underneath. Found early, fluoride or a small filling is often enough.",
  parent=("kids-dentistry", "Children's Dentistry"), who=("dr-fatma-hesham", "Who treats your child: Dr. Fatma Hesham, pediatric dentist"),
  glance=(("Price", "Check-up EGP 500, including an X-ray if your child needs one, then a written price before treatment"), ("When to book", "As soon as you see a spot, a hole or signs of pain"), ("Dentist", a("dr-fatma-hesham", "Dr. Fatma Hesham")), ("Book", f"WhatsApp or call {TEL}, open Sat–Thu 2–10 PM")),
  body='<h2 id="urgent">When is it urgent?</h2><p>Contact us the same day if pain wakes your child at night, there is swelling or a pimple on the gum beside the tooth, or a decayed tooth has broken and hurts.</p><p><b>Go to a hospital emergency department straight away</b> for facial swelling that is growing or is near the eye or under the jaw, a high fever with swelling, or trouble breathing, swallowing or opening the mouth.</p>'
   + '<h2 id="signs">Signs of decay in baby teeth</h2><ul><li>A chalky white patch near the gum, which can be the first sign.</li><li>A brown or black spot, or a hole in the tooth.</li><li>Pain with sweet, hot or cold food and drinks.</li><li>Chewing on one side, or refusing food your child used to like.</li></ul><p>Early decay may not hurt at all, so check-ups matter even when your child isn\'t complaining. Not every spot is decay, and a check-up tells them apart.</p>'
   + '<h2 id="treatment">Treatment for baby tooth decay, stage by stage</h2>'
   + table(("Stage", "Treatment that may suit it"), (("White patch, no hole", "Fluoride varnish, changes to brushing and diet, and monitoring"), ("Small hole", "A tooth-coloured filling"), ("Large decay in a back baby tooth", "May need a crown to protect it, because large fillings come out more easily"), ("Decay has reached the nerve", "Nerve treatment for the baby tooth if its condition allows, or removal"), ("An abscess, or a tooth that can\'t be restored", "Usually removal, then we check whether a space maintainer is needed")))
   + '<p>The decision depends on your child\'s age, how long until the tooth is due to fall out, and how deep the decay is. If the tooth is about to fall out and there is no pain, monitoring may be enough.</p>'
   + '<h2 id="extraction">When is a baby tooth removed, and does it cause harm?</h2><p>Removal is an option when the tooth can\'t be restored or infection keeps coming back. A baby tooth holds space for the permanent one, so if it is lost early, the teeth beside it can tilt into the gap. Some children need a space maintainer, and Dr. Fatma tells you if yours does.</p>'
   + '<h2 id="until">Until the appointment</h2><ul><li>Give a painkiller suited to your child\'s age and weight, as advised by a pharmacist or doctor. Aspirin is not suitable for children.</li><li>Don\'t put a painkiller, clove oil or alcohol on the gum.</li><li>Keep brushing gently, including around the decayed tooth.</li><li>Cut down on sugary and sticky food.</li><li>Don\'t start antibiotics on your own. They don\'t treat decay, and the dentist decides if your child needs them.</li></ul>'
   + '<h2 id="prevention">Protecting the other teeth</h2><ul><li>Brush twice a day with fluoride toothpaste: a thin smear under 3, a pea-sized amount from 3 to 6.</li><li>Make brushing the last thing before sleep, with no bottle of milk or juice in bed.</li><li>Keep sweets and juice to mealtimes.</li><li>Fluoride varnish at least twice a year from age 3.</li><li>Book the first dental visit when the first teeth appear, or before 12 months.</li></ul>',
  faq=[("Should decayed baby teeth be treated or left to fall out?", "Usually treated. The tooth may stay for years, and decay can cause pain and an abscess and affect the permanent tooth. If it is about to fall out and there is no pain, the dentist may only monitor it."),
       ("Does decay in baby teeth affect the permanent teeth?", "It can. Infection at the root of a baby tooth is close to the permanent tooth forming underneath, and losing a baby tooth early can reduce the space for the new one."),
       ("Can a baby tooth have nerve treatment?", "In some cases, yes: when decay has reached the nerve, the tooth can still be restored and it isn't due to fall out soon. The dentist decides after a check-up, with an X-ray if your child needs one."),
       ("Does a filling in a baby tooth hurt?", "The dentist explains each step to your child and uses local anaesthetic if the treatment needs it. A small filling sometimes needs none. After an anaesthetic, watch that your child doesn't bite their lip until the feeling returns."),
       ("At what age can decay start?", "As soon as teeth come through. That is why the first visit is when the first teeth appear, or before your child is 12 months old."),
       ("How much is a children's dental check-up?", "A check-up at Enhanced Dental Clinic is EGP 500, including an X-ray if your child needs one. You get the treatment price in writing before we start.")],
  nxt=[("kids-dentistry", "Children's dentist in 6th of October"), ("dr-fatma-hesham", "Dr. Fatma Hesham, pediatric dentist"), ("is-it-a-dental-emergency", "Is it a dental emergency?"), ("toothache-at-night", "Toothache at night: what to do"), ("emergency-dental-care", "Emergency dentist")],
  link="Baby tooth decay: treat, remove or wait?", more="More detail: treating baby tooth decay, stage by stage"),
}

for pre, e in PAGES.items():
    r.page(pre, SLUG, dict(e, sources=SOURCES, image="kids-dentist-dr-fatma-hesham", aside_from="kids-dentistry"))
    p = f"{pre}kids-dentistry.html"; s = r.read(p)
    if f'href="{SLUG}.html"' not in s:
        i = s.find('<h2 id="baby-teeth-treatment">'); r.must(i > 0, f"{p}: baby teeth section not found")
        j = s.index("</ul>", i) + len("</ul>")
        r.write(p, s[:j] + f'<p>{a(SLUG, e["more"])}</p>' + s[j:])
    r.link(pre, SLUG, e["link"], ("dr-fatma-hesham", "signs-you-need-a-filling", "is-it-a-dental-emergency", "toothache-at-night", "cosmetic-fillings"))
r.register(SLUG, "kids-dentistry", [("en/", PAGES["en/"]["h1"], PAGES["en/"]["desc"]), ("", PAGES[""]["h1"], PAGES[""]["desc"])])
print("baby-tooth-decay: page pair added")
