"""23 Dec 2026: "حشو اسنان 6 اكتوبر" is not on page 1 and the owner wants more fillings patients. The results that do rank
are about laser fillings, decay and filling doctors, and people also search for broken or lost fillings. Makes the fillings page
lead with the plain search term, adds laser / lost filling / pain after filling sections and FAQs, answers broken fillings on the
signs page, and links both pages from related ones. Published prices only. Idempotent; stops the build on a missing anchor."""
import sys, re, json, pathlib, html

root = pathlib.Path(sys.argv[1])
GOLD = 'style="color:var(--gold)"'
MARK = "<!--fillings-boost-->"
changed = set()


def must(ok, msg):
    if not ok: raise SystemExit("fillings-boost: " + msg)


def once(s, old, new, what):
    if new in s: return s
    must(s.count(old) == 1, f"{what}: expected 1 match, got {s.count(old)}: {old[:60]!r}")
    return s.replace(old, new)


def text(t): return re.sub(r"<[^>]+>", "", t)


def add_faq(s, items, what):
    """Add questions to the visible list and to the FAQPage data, right after the first question."""
    for q, a in items:
        if f"<summary>{html.escape(q, quote=False)}</summary>" in s: continue
        i = s.find('<div class="faq">'); must(i > 0, f"{what}: no FAQ list")
        j = s.find("</details>", i) + len("</details>")
        s = s[:j] + f"<details><summary>{html.escape(q, quote=False)}</summary><p>{a}</p></details>" + s[j:]

    def data(m):
        d = json.loads(m[1])
        if d.get("@type") != "FAQPage": return m[0]
        have = {x["name"] for x in d["mainEntity"]}
        for q, a in items:
            if q not in have:
                d["mainEntity"].insert(1, {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(text(a))}})
        return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', data, s, flags=re.S)
    must(all(json.dumps(q, ensure_ascii=False) in s for q, _ in items), f"{what}: FAQ data not updated")
    return s


T = {
 "": dict(
  swaps=[
   ('<h1 class="display h1">حشو الأسنان التجميلي في 6 أكتوبر</h1>', '<h1 class="display h1">حشو الأسنان في 6 أكتوبر</h1>'),
   ('<p class="lead">لا يسبب التسوس ألمًا في البداية، ولذلك يسهل إهماله. تعيد الحشوات التجميلية السن إلى شكلها وتبدو طبيعية.</p>',
    '<p class="lead">حشو تجميلي بلون السنة من 1,500 جنيه مع د. أحمد ناصر في ويست جيت، 6 أكتوبر، وغالبًا في زيارة واحدة. لعلاج التسوس، والسنة المكسورة، وتغيير الحشو القديم أو اللي وقع.</p>'),
   ("<li>حشوات قديمة داكنة تريد استبدالها بحشوات بلون السن.</li>",
    "<li>حشوات قديمة داكنة تريد استبدالها بحشوات بلون السن.</li><li>حشو وقع أو اتكسر، في الضروس أو السنان الأمامية.</li>"),
  ],
  before="<h2>المخاطر والحدود</h2>",
  body=f'''<h2 id="lost-filling" style="scroll-margin-top:110px">الحشو وقع أو اتكسر، أعمل إيه؟</h2><p>احجز كشف في أقرب وقت حتى لو مفيش وجع، لأن السنة من غير الحشو بتبقى مكشوفة للتسوس والكسر. ولحد ما تيجي:</p><ul><li>ما تمضغش على الناحية دي، وابعد عن الأكل الناشف واللازق.</li><li>نضّف المكان بفرشة ناعمة، واتمضمض بمية دافية.</li><li>ما تلزقش الحشو بأي لاصق في البيت.</li></ul><p>لو التسوس لسه بعيد عن العصب، غالبًا بنعمل حشو جديد. ولو السنة ضعفت، ممكن تحتاج <a href="dental-crowns.html" {GOLD}>طربوش</a>. ولو فيه ورم أو وجع شديد، كلّم <a href="emergency-dental-care.html" {GOLD}>خط الطوارئ</a>.</p>
<h2 id="laser-filling" style="scroll-margin-top:110px">حشو الأسنان بالليزر: حقيقي ولا اسم؟</h2><p>في مصر، «حشو الليزر» هو الاسم الشائع للحشو التجميلي الأبيض (الكومبوزيت). الضوء الأزرق بيصلّب مادة الحشو في ثواني، وهو ضوء عادي مش ليزر. يعني لو بتدور على حشو ليزر في 6 أكتوبر، غالبًا ده هو الحشو اللي تقصده، وبيبدأ عندنا من 1,500 جنيه للسنة.</p>
<h2 id="pain-after-filling" style="scroll-margin-top:110px">وجع بعد الحشو: إمتى طبيعي وإمتى أرجع؟</h2><ul><li><strong>غالبًا طبيعي:</strong> حساسية خفيفة من البارد أو الضغط، بتقل يوم بعد يوم.</li><li><strong>ارجع نظبطه:</strong> حاسس إن الحشو عالي، أو بيوجعك لما تعض.</li><li><strong>كلّمنا بسرعة:</strong> وجع نابض، أو وجع بيصحّيك بالليل، أو ورم. ممكن يكون <a href="tooth-nerve-inflammation.html" {GOLD}>التهاب في العصب</a>.</li></ul>
''',
  faq=[("الحشو وقع مني، ينفع يتعمل من تاني؟", "غالبًا أيوه، بحشو جديد بعد ما ننضف السنة ونتأكد إن مفيش تسوس تحته. لو السنة ضعفت أو التسوس وصل للعصب، بنشرحلك البديل وسعره قبل ما نبدأ."),
       ("مين بيعمل حشو الأسنان في عيادة إنهانسد؟", "د. أحمد ناصر، طبيب أسنان ترميمي ومؤسس العيادة. وحشو أسنان الأطفال مع د. فاطمة هشام، طبيبة أسنان الأطفال.")],
  signs_before="<h2>ليه عدم الوجع مش معناه إن مفيش تسوس</h2>",
  signs=f'''<h2 id="broken-filling" style="scroll-margin-top:110px">إزاي أعرف إن الحشو القديم اتكسر أو محتاج يتغير؟</h2><ul><li>لسانك بيحس بحرف حاد أو حفرة مكان الحشو.</li><li>وجع لما تعض، أو حساسية جديدة من البارد أو الحلو في نفس السنة.</li><li>أكل بيتحشر حوالين الحشو، أو خط غامق على حرفه.</li><li>حتة من الحشو اتحركت أو وقعت.</li></ul><p>الحشو ممكن يتشرخ من غير وجع، والكشف بيوضح لو محتاج تلميع أو تغيير. <a href="cosmetic-fillings.html#lost-filling" {GOLD}>الحشو وقع؟ اعمل كده لحد ما تيجي</a>، وشوف <a href="cosmetic-fillings.html#prices" {GOLD}>سعر حشو الأسنان في 6 أكتوبر</a>.</p>''',
  foot=("الحشوات التجميلية", "حشو الأسنان"), next_h="اقرأ أيضًا", more="حشو الأسنان في 6 أكتوبر", signs_t="علامات تدل على حاجتك إلى حشو أسنان", day="23 ديسمبر 2026"),
 "en/": dict(
  swaps=[
   ('<h1 class="display h1">Tooth-Coloured Fillings in 6th of October</h1>', '<h1 class="display h1">Tooth Fillings in 6th of October</h1>'),
   ("<p class=\"lead\">Decay doesn&#x27;t always hurt at first, which is why it is easy to miss. Tooth-coloured composite fillings restore the tooth and blend in.</p>",
    '<p class="lead">Tooth-coloured fillings from EGP 1,500 per tooth with Dr. Ahmed Nasser at Westgate, 6th of October, usually in one visit. For cavities, chipped teeth, and old, broken or lost fillings.</p>'),
   ("<li>Old dark fillings that you want replaced with tooth-coloured ones.</li>",
    "<li>Old dark fillings that you want replaced with tooth-coloured ones.</li><li>Broken or lost fillings, in back or front teeth.</li>"),
  ],
  before="<h2>Risks and limitations</h2>",
  body=f'''<h2 id="lost-filling" style="scroll-margin-top:110px">Lost or broken filling: what to do</h2><p>Book a check-up soon, even if it doesn't hurt, because the tooth is open to decay and breakage without its filling. Until then:</p><ul><li>Don't chew on that side, and avoid hard or sticky food.</li><li>Keep the area clean with a soft brush and rinse with warm water.</li><li>Don't glue the filling back in at home.</li></ul><p>If the decay is still away from the nerve, a new filling is usually enough. A weakened tooth may need a <a href="dental-crowns.html" {GOLD}>crown</a>. For swelling or severe pain, call the <a href="emergency-dental-care.html" {GOLD}>emergency line</a>.</p>
<h2 id="laser-filling" style="scroll-margin-top:110px">Is a "laser filling" really a laser?</h2><p>In Egypt, "laser filling" is the common name for a white composite filling. A blue curing light hardens the material in seconds, and it is not a laser. If you are looking for a laser filling in 6th of October, this is most likely what you mean, and it starts from EGP 1,500 per tooth at our clinic.</p>
<h2 id="pain-after-filling" style="scroll-margin-top:110px">Pain after a filling: what is normal?</h2><ul><li><strong>Usually normal:</strong> mild sensitivity to cold or pressure that eases day by day.</li><li><strong>Come back for an adjustment:</strong> the filling feels high, or it hurts when you bite.</li><li><strong>Contact us quickly:</strong> throbbing pain, pain that wakes you at night, or swelling. It may be <a href="tooth-nerve-inflammation.html" {GOLD}>nerve inflammation</a>.</li></ul>
''',
  faq=[("My filling fell out. Can it be replaced?", "Usually, yes, with a new filling once the tooth is cleaned and checked for decay. If the tooth is weak or the decay has reached the nerve, we explain the alternative and its price before we start."),
       ("Who does fillings at Enhanced Dental Clinic?", "Dr. Ahmed Nasser, restorative dentist and founder of the clinic. Children's fillings are with Dr. Fatma Hesham, paediatric dentist.")],
  signs_before="<h2>Why no pain doesn&#x27;t mean no decay</h2>",
  signs=f'''<h2 id="broken-filling" style="scroll-margin-top:110px">What does a broken or damaged filling feel like?</h2><ul><li>Your tongue finds a sharp edge or a gap where the filling was smooth.</li><li>Pain when you bite, or new sensitivity to cold or sweet in the same tooth.</li><li>Food catches around the filling, or a dark line shows at its edge.</li><li>A piece of the filling moves or comes out.</li></ul><p>A filling can crack without any pain, and a check-up shows whether it needs polishing or replacing. <a href="cosmetic-fillings.html#lost-filling" {GOLD}>What to do if a filling falls out</a>, and <a href="cosmetic-fillings.html#prices" {GOLD}>tooth filling prices in 6th of October</a>.</p>''',
  foot=("Cosmetic Fillings", "Tooth Fillings"), next_h="Read next", more="Tooth fillings in 6th of October", signs_t="Signs you may need a dental filling", day="23 December 2026"),
}


def fresh(s, day):
    s = re.sub(r'"dateModified": "20\d\d-\d\d-\d\d"', '"dateModified": "2026-12-23"', s)
    return re.sub(r'<time datetime="20\d\d-\d\d-\d\d">([^<\d]*)\d+ \S+ 20\d\d', lambda m: f'<time datetime="2026-12-23">{m[1]}{day}', s)


RELATED = ("emergency-dental-care", "kids-dentistry", "scaling-and-polishing", "tooth-sensitivity", "broken-tooth")
# Pages without a "read next" list get one sentence before their questions
L = lambda anchor, label: f'<a href="cosmetic-fillings.html{anchor}" {GOLD}>{label}</a>'
SENTENCE = {
 "toothache-at-night.html": "لو الوجع سببه تسوس لسه ما وصلش للعصب، غالبًا بيكفي " + L("", "حشو الأسنان") + ".",
 "tooth-nerve-inflammation.html": "لو التسوس لسه ما وصلش للعصب، " + L("", "حشو الأسنان العادي") + " غالبًا بيكفي، علشان كده الكشف بدري بيفرق.",
 "root-canal-cost.html": "ولو الكشف بيّن إن التسوس لسه بعيد عن العصب، " + L("#prices", "حشو الأسنان العادي") + " بيبدأ من 1,500 جنيه للسنة.",
 "is-it-a-dental-emergency.html": "حشوك وقع من غير وجع أو ورم؟ غالبًا يستنى أقرب ميعاد. " + L("#lost-filling", "اعمل إيه لو الحشو وقع") + ".",
 "en/toothache-at-night.html": "If the pain comes from decay that has not reached the nerve, a " + L("", "tooth filling") + " is usually enough.",
 "en/tooth-nerve-inflammation.html": "If decay has not reached the nerve yet, a normal " + L("", "tooth filling") + " is usually enough, so an early check-up matters.",
 "en/root-canal-cost.html": "If the check-up shows the decay is still away from the nerve, a normal " + L("#prices", "tooth filling") + " starts from EGP 1,500 per tooth.",
 "en/is-it-a-dental-emergency.html": "Lost a filling without pain or swelling? It can usually wait for the next appointment. " + L("#lost-filling", "What to do if a filling falls out") + ".",
}
linked = 0
for d, t in T.items():
    pages = {p: p.read_text(encoding="utf-8") for p in sorted((root / d).glob("*.html"))}
    before = dict(pages)
    # 1. The fillings page
    p = root / d / "cosmetic-fillings.html"; s = pages[p]
    for old, new in t["swaps"]: s = once(s, old, new, p.name)
    if MARK not in s: s = once(s, t["before"], MARK + t["body"] + t["before"], p.name)
    s = once(s, '<h2 id="prices">', '<h2 id="prices" style="scroll-margin-top:110px">', p.name)
    pages[p] = fresh(add_faq(s, t["faq"], p.name), t["day"])
    # 2. Broken fillings on the signs page
    p = root / d / "signs-you-need-a-filling.html"; s = pages[p]
    if MARK not in s:
        alt = t["signs_before"].replace("&#x27;", "'")
        s = once(s, t["signs_before"] if t["signs_before"] in s else alt, MARK + t["signs"] + t["signs_before"], p.name)
    pages[p] = fresh(s, t["day"])
    # 3. The footer link says what people search for
    for p, s in pages.items():
        pages[p] = s.replace(f'<a href="cosmetic-fillings.html">{t["foot"][0]}</a>', f'<a href="cosmetic-fillings.html">{t["foot"][1]}</a>')
    # 4. Links from related pages, where they have a "read next" list
    for name in RELATED:
        p = root / d / f"{name}.html"; s = pages[p]
        m = re.search(rf'<h2[^>]*>{t["next_h"]}</h2>(?:<div[^>]*>)?<ul[^>]*>(.*?)</ul>', s, flags=re.S)
        must(m, f"{d}{name}: no read-next list")
        items = m[1]
        for href, label in (("cosmetic-fillings.html", t["more"]), ("signs-you-need-a-filling.html", t["signs_t"])):
            if f'href="{href}"' not in items: items += f'<li><a href="{href}">{label}</a></li>'
        pages[p] = s[:m.start(1)] + items + s[m.end(1):]; linked += 1
    for rel, line in SENTENCE.items():
        p = root / rel
        if p not in pages or MARK in pages[p]: continue
        s, n = re.subn(r'(<h2[^>]*>[^<]*</h2>(?:<!--[\w-]+-->)?<div class="faq">)', lambda m: f"{MARK}<p>{line}</p>{m[1]}", pages[p], count=1)
        must(n == 1, f"{rel}: no question list"); pages[p] = s
    for p, s in pages.items():
        if s != before[p]: p.write_text(s, encoding="utf-8"); changed.add(p)
print(f"fillings boost: {len(changed)} files changed, {linked} related pages checked")
