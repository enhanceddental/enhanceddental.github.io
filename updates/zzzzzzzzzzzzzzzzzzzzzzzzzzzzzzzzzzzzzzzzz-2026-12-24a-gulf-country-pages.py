"""24 Dec 2026: one Arabic planning page per Gulf country (Saudi Arabia, UAE, Kuwait, Qatar, Bahrain, Oman).
Dr. Ahmed asked for pages that Gulf patients can find on Google, without links from the menu, home page
or footer. They are linked from the Arabic Gulf questions page, the sitemap and llms.txt only.
Each page has its own flights, weekend, clinic hours in local time, prices in local currency and questions.
Clinic facts come from pages already on the site. Rates: Central Bank of Egypt, 22 December 2026.
Direct routes checked 23 December 2026. Must run last: it is built from the finished Gulf questions page.
Idempotent; stops the build if the page layout has changed."""
import sys, re, json, html, pathlib, urllib.parse

root = pathlib.Path(sys.argv[1])
SITE, HUB, DAY = "https://enhanceddentalclinic.com/", "dental-treatment-egypt-gulf-faq", "2026-12-24"
GOLD = 'style="color:var(--gold)"'

def must(ok, msg):
    if not ok: raise SystemExit("gulf country pages: " + msg)

IMPLANT, SHADA, MOMEN, AHMED = "د. محمود عاطف، طبيب زراعة الأسنان", "د. شذى جمال، أخصائية التركيبات والتجميل", "د. مؤمن جبر، أخصائي علاج الجذور", "د. أحمد ناصر، مؤسس العيادة وطبيب أسنان ترميمي"
# treatment, trips, visits, lowest EGP, highest EGP, unit, dentist
T = [("زراعة سن مع التلبيسة", "رحلتان على الأقل عادةً", "تُوضع الزرعة في الرحلة الأولى، وتُركّب التلبيسة النهائية عادةً بعد 3 إلى 6 أشهر من الالتئام.", 12500, 31500, "للسن حسب النظام", IMPLANT),
     ("فينير الإيماكس", "رحلة واحدة أطول عادةً", "زيارتان إلى ثلاث. اسألنا عن عدد الأيام قبل الحجز، واترك يومًا إضافيًا قبل العودة.", 5000, 5000, "للسن", SHADA),
     ("فينير الكومبوزيت", "رحلة واحدة", "زيارة واحدة غالبًا.", 2500, None, "للسن", SHADA),
     ("تلبيسات الزيركون", "رحلة واحدة أطول عادةً", "زيارتان عادةً. اسألنا عن عدد الأيام قبل الحجز.", 3400, 5400, "للتلبيسة على سن طبيعي", SHADA),
     ("علاج العصب", "رحلة واحدة عادةً", "أسنان كثيرة تنتهي في زيارة واحدة، والقنوات المعقدة تحتاج إلى زيارتين أو أكثر. وللتلبيسة سعر منفصل.", 3000, None, "", MOMEN),
     ("التبييض في العيادة", "رحلة واحدة", "زيارة واحدة.", 3000, None, "", AHMED)]

C = {
"saudi-arabia": dict(code="ar-SA", name="السعودية", cur="ريال سعودي", rate=14.37, dec=0,
  title="علاج الأسنان في مصر للسعوديين والمقيمين في السعودية | إنهانسد",
  desc="قادم من الرياض أو جدة لعلاج أسنانك في مصر؟ الأسعار بالريال السعودي، والرحلات المباشرة إلى سفنكس، وعدد الزيارات لكل علاج.",
  h1="علاج الأسنان في مصر للقادمين من السعودية",
  lead="باختصار: توجد رحلات مباشرة من الرياض وجدة إلى مطار سفنكس القريب من العيادة. تكفي زيارة واحدة عادةً للفحص أو التبييض، ويحتاج فينير الإيماكس إلى زيارتين أو ثلاث، والزراعة إلى رحلتين على الأقل.",
  cities=["الرياض", "جدة", "مكة المكرمة", "المدينة المنورة", "الدمام أو الخبر", "أبها", "تبوك", "مدينة أخرى"],
  fly="تعرض طيران ناس رحلات مباشرة من الرياض وجدة إلى مطار سفنكس الدولي في الجيزة.", spx=True,
  days="عطلتك الجمعة والسبت، والعيادة مغلقة يوم الجمعة. لذلك تمنحك عطلة نهاية الأسبوع يوم علاج واحدًا هو السبت. ومن الأحد إلى الخميس تعمل العيادة كل يوم.",
  hours="مواعيد العيادة من 2 ظهرًا إلى 10 مساءً بتوقيت مصر، أي من 3 عصرًا إلى 11 مساءً بتوقيت السعودية في الشتاء.",
  own_h="زراعة الأسنان على إجازتين",
  own="إذا كنت مقيمًا في السعودية وتنزل إلى مصر أكثر من مرة في السنة، فيمكن توزيع الزراعة على إجازتين. تُوضع الزرعة في الأولى بعد الفحص والأشعة، وتُركّب التلبيسة في الثانية بعد 3 إلى 6 أشهر عادةً. أخبرنا بموعدي الإجازتين قبل الحجز، لنعرف هل المدة بينهما مناسبة لحالتك.",
  faq=[("هل يكفي يوم السبت وحده لعلاج أسناني؟", "يكفي عادةً للفحص مع الأشعة أو التبييض أو تنظيف الجير أو الحشوة. ولا يكفي لفينير الإيماكس أو التلبيسات أو الزراعة الكاملة."),
       ("كم سعر الزراعة بالريال السعودي؟", "الزرعة مع تلبيسة الزيركون الألماني من 12,500 إلى 31,500 جنيه حسب النظام، أي نحو {12500} إلى {31500} ريال سعودي. ويُحسب ترقيع العظم منفصلًا إن احتجت إليه."),
       ("أي مطار أختار: سفنكس أم القاهرة؟", "سفنكس أقرب، فهو على بعد نحو 16 كم من العيادة في خط مستقيم، ومطار القاهرة على بعد نحو 46 كم. اختر الموعد المناسب لك أولًا، فالرحلات إلى القاهرة أكثر.")]),
"uae": dict(code="ar-AE", name="الإمارات", cur="درهم إماراتي", rate=14.67, dec=0,
  title="علاج الأسنان في مصر للقادمين من الإمارات | إنهانسد",
  desc="هل تكفي عطلة السبت والأحد لعلاج أسنانك في مصر؟ الأسعار بالدرهم، والرحلات المباشرة من دبي وأبوظبي والشارقة، وعدد الزيارات.",
  h1="علاج الأسنان في مصر للقادمين من الإمارات",
  lead="باختصار: تعمل العيادة يومي السبت والأحد، لذلك تمنحك عطلة نهاية الأسبوع يومي علاج متتاليين. ويناسب ذلك الفحص والتبييض وفينير الكومبوزيت وكثيرًا من حالات علاج العصب، ولا يناسب الزراعة الكاملة أو فينير الإيماكس.",
  cities=["دبي", "أبوظبي", "الشارقة", "العين", "عجمان", "رأس الخيمة", "الفجيرة", "مدينة أخرى"],
  fly="توجد رحلات مباشرة إلى مطار سفنكس الدولي في الجيزة من دبي مع فلاي دبي، ومن أبوظبي والشارقة مع العربية للطيران.", spx=True,
  days="السبت والأحد كلاهما يوم عمل في العيادة. وإذا كانت عطلتك تبدأ الجمعة كما في الشارقة، فاجعل الجمعة للسفر والراحة لأن العيادة مغلقة فيها.",
  hours="مواعيد العيادة من 2 ظهرًا إلى 10 مساءً بتوقيت مصر، أي من 4 عصرًا إلى منتصف الليل بتوقيت الإمارات في الشتاء.",
  own_h="كيف تستفيد من يومين متتاليين؟",
  own="اجعل السبت للفحص والأشعة والخطة المكتوبة، ثم ابدأ العلاج في اليوم نفسه أو يوم الأحد بحسب ما يقرره الطبيب. أرسل مشكلتك وأي أشعة حديثة قبل السفر، لنخبرك بصراحة هل يكفي يومان أم تحتاج إلى أيام أكثر.",
  faq=[("هل أستطيع تركيب فينير في عطلة نهاية أسبوع؟", "فينير الكومبوزيت يُنجز غالبًا في زيارة واحدة. أما فينير الإيماكس فيُصنع في المختبر ويحتاج إلى زيارتين أو ثلاث، لذلك خطط لإقامة أطول."),
       ("كم سعر فينير الإيماكس بالدرهم؟", "5,000 جنيه للسن، أي نحو {5000} درهمًا إماراتيًا. ويبدأ فينير الكومبوزيت من 2,500 جنيه، أي نحو {2500} درهمًا."),
       ("هل تستحق زرعة واحدة السفر من الإمارات؟", "في كثير من الأحيان لا، لأنها تعني رحلتين مع الإقامة. قارن التكلفة كاملة مع طبيب قريب منك. ويصبح السفر أنسب عند علاج عدة أسنان، أو إذا كنت تزور مصر بانتظام.")]),
"kuwait": dict(code="ar-KW", name="الكويت", cur="دينار كويتي", rate=173.6, dec=1,
  title="علاج الأسنان في مصر للقادمين من الكويت | إنهانسد",
  desc="قادم من الكويت لعلاج أسنانك في مصر؟ الأسعار بالدينار الكويتي، والرحلات المباشرة إلى سفنكس، وترتيب علاج أكثر من سن في رحلة واحدة.",
  h1="علاج الأسنان في مصر للقادمين من الكويت",
  lead="باختصار: توجد رحلات مباشرة من الكويت إلى مطار سفنكس القريب من العيادة. وإذا كنت تحتاج إلى أكثر من علاج، فالترتيب الصحيح أهم من السرعة، والخطة النهائية تُكتب بعد الفحص والأشعة.",
  cities=["مدينة الكويت", "حولي", "السالمية", "الفروانية", "الأحمدي", "الجهراء", "منطقة أخرى"],
  fly="توجد رحلات مباشرة من الكويت إلى مطار سفنكس الدولي في الجيزة مع طيران الجزيرة والخطوط الجوية الكويتية.", spx=True,
  days="عطلتك الجمعة والسبت، والعيادة مغلقة يوم الجمعة. لذلك إن كنت تحتاج إلى أكثر من زيارة، فالوصول يوم الجمعة وبدء العلاج السبت يمنحك ستة أيام عمل متتالية حتى الخميس.",
  hours="مواعيد العيادة من 2 ظهرًا إلى 10 مساءً بتوقيت مصر، أي من 3 عصرًا إلى 11 مساءً بتوقيت الكويت في الشتاء.",
  own_h="أكثر من علاج في رحلة واحدة",
  own="نبدأ بمشكلات اللثة والتسوس، ثم علاج العصب، ثم التبييض إن رغبت فيه، وبعده الفينير أو التلبيسات. ويأتي التبييض قبلها لأنه لا يغيّر لون السيراميك. وما يمكن إنجازه في إقامتك يتحدد بعد الفحص، فلا تحجز العودة في اليوم نفسه لآخر زيارة.",
  faq=[("كم سعر علاج العصب بالدينار الكويتي؟", "يبدأ من 3,000 جنيه، أي نحو {3000} دينارًا كويتيًا. وللتلبيسة بعده سعر منفصل، من 3,400 إلى 5,400 جنيه على السن الطبيعي، أي نحو {3400} إلى {5400} دينارًا."),
       ("لدي ألم الآن، هل أنتظر موعد السفر؟", "لا تنتظر إذا كان الألم شديدًا، وراجع طبيب أسنان قريبًا منك في الكويت. وتوجّه إلى الطوارئ عند انتشار التورم أو ارتفاع الحرارة أو صعوبة التنفس أو البلع."),
       ("هل أدفع بالدينار الكويتي في العيادة؟", "الأسعار بالجنيه المصري، ويمكنك الدفع بالبطاقة، أو نقدًا بالجنيه المصري أو الدولار الأمريكي أو اليورو. وأرقام الدينار هنا للتقدير فقط.")]),
"qatar": dict(code="ar-QA", name="قطر", cur="ريال قطري", rate=14.77, dec=0,
  title="علاج الأسنان في مصر للقادمين من قطر | إنهانسد",
  desc="تقيم في الدوحة وتحتاج إلى علاج عدة أسنان في مصر؟ الأسعار بالريال القطري، والسفر عبر مطار القاهرة، ومتى تقسم الخطة على رحلتين.",
  h1="علاج الأسنان في مصر للقادمين من قطر",
  lead="باختصار: الرحلات المباشرة من الدوحة تصل إلى مطار القاهرة الدولي. وإذا كانت خطتك كبيرة أو تشمل الزراعة، فالأفضل أن تتوقع أكثر من رحلة وتطلب خطة مكتوبة بالمراحل بعد الفحص.",
  cities=["الدوحة", "الريان", "الوكرة", "الخور", "أم صلال", "مدينة أخرى"],
  fly="توجد رحلات مباشرة من الدوحة إلى مطار القاهرة الدولي مع الخطوط الجوية القطرية ومصر للطيران.", spx=False,
  days="عطلتك الجمعة والسبت، والعيادة مغلقة يوم الجمعة، فيبقى السبت يوم العلاج الوحيد في عطلة قصيرة. وللخطط الكبيرة اختر أسبوعًا كاملًا يبدأ السبت.",
  hours="مواعيد العيادة من 2 ظهرًا إلى 10 مساءً بتوقيت مصر، أي من 3 عصرًا إلى 11 مساءً بتوقيت قطر في الشتاء.",
  own_h="خطة كبيرة على مراحل",
  own="إذا كنت تحتاج إلى عدة أسنان، فاكتب قائمة بكل ما يزعجك وأرسلها مع أي أشعة حديثة. بعد الفحص نكتب لك المراحل والمدة والتكلفة. وإذا شملت الخطة الزراعة، تُوضع الزرعات في الرحلة الأولى، وتُركّب التلبيسات النهائية عادةً بعد 3 إلى 6 أشهر.",
  faq=[("كم تكلفة الزراعة بالريال القطري؟", "الزرعة مع تلبيسة الزيركون الألماني من 12,500 إلى 31,500 جنيه حسب النظام، أي نحو {12500} إلى {31500} ريال قطري. ويُحسب ترقيع العظم منفصلًا إن احتجت إليه."),
       ("هل أعرف التكلفة الكاملة قبل السفر؟", "تعرف الأسعار المعلنة لكل علاج وعدد الزيارات المتوقع. أما التكلفة الكاملة فتُكتب بعد الفحص والأشعة في العيادة وقبل بدء العلاج."),
       ("كم تبعد العيادة عن مطار القاهرة؟", "نحو 46 كم في خط مستقيم. تقع العيادة في مدينة 6 أكتوبر غرب القاهرة الكبرى. استخدم خرائط جوجل لمعرفة وقت الطريق الفعلي.")]),
"bahrain": dict(code="ar-BH", name="البحرين", cur="دينار بحريني", rate=142.8, dec=1,
  title="علاج الأسنان في مصر للقادمين من البحرين | إنهانسد",
  desc="تفكر في فينير أو تلبيسات في مصر وأنت في البحرين؟ الأسعار بالدينار البحريني، والرحلات المباشرة إلى القاهرة، وأسئلة تطرحها قبل السفر.",
  h1="علاج الأسنان في مصر للقادمين من البحرين",
  lead="باختصار: الرحلات المباشرة من البحرين تصل إلى مطار القاهرة الدولي. ويحتاج فينير الإيماكس إلى زيارتين أو ثلاث والتلبيسات إلى زيارتين عادةً، لذلك اسألنا عن عدد الأيام قبل شراء التذكرة.",
  cities=["المنامة", "المحرق", "الرفاع", "مدينة حمد", "مدينة عيسى", "سترة", "مدينة أخرى"],
  fly="توجد رحلات مباشرة من البحرين إلى مطار القاهرة الدولي مع طيران الخليج ومصر للطيران.", spx=False,
  days="عطلتك الجمعة والسبت، والعيادة مغلقة يوم الجمعة. لذلك لا تكفي عطلة نهاية الأسبوع للفينير أو التلبيسات، وتحتاج إلى أيام عمل بعدها.",
  hours="مواعيد العيادة من 2 ظهرًا إلى 10 مساءً بتوقيت مصر، أي من 3 عصرًا إلى 11 مساءً بتوقيت البحرين في الشتاء.",
  own_h="قبل أن تقرر الفينير",
  own="اسأل أي عيادة، ونحن منها: من سيعالجني؟ وما اسم المادة؟ وكم سنًا أحتاج فعلًا؟ وكم زيارة؟ وماذا يشمل السعر؟ ومع من أتواصل بعد عودتي؟ وأرسل لنا صورة لابتسامتك من الأمام والجانبين. نخبرك بما يمكن توقعه، والقرار النهائي بعد الفحص.",
  faq=[("كم سعر الفينير بالدينار البحريني؟", "فينير الإيماكس 5,000 جنيه للسن، أي نحو {5000} دينارًا بحرينيًا. ويبدأ فينير الكومبوزيت من 2,500 جنيه، أي نحو {2500} دينارًا."),
       ("هل أبيّض أسناني قبل الفينير أم بعده؟", "قبله، لأن التبييض لا يغيّر لون السيراميك. ويحدد الطبيب بعد الفحص هل يناسبك التبييض ومتى يبدأ الفينير."),
       ("ماذا آخذ معي قبل العودة إلى البحرين؟", "اطلب نسخة من الأشعة وأسماء المواد المستخدمة وتعليمات العناية. فإذا احتجت إلى طبيب قريب منك لاحقًا، ستكون لديه المعلومات اللازمة.")]),
"oman": dict(code="ar-OM", name="عُمان", cur="ريال عماني", rate=139.8, dec=1,
  title="علاج الأسنان في مصر للقادمين من عُمان | إنهانسد",
  desc="قادم من مسقط لعلاج أسنانك في مصر؟ الأسعار بالريال العماني، والرحلات المباشرة إلى سفنكس، وما يناسب رحلة قصيرة أو إقامة أسبوع.",
  h1="علاج الأسنان في مصر للقادمين من عُمان",
  lead="باختصار: توجد رحلات مباشرة من مسقط إلى مطار سفنكس القريب من العيادة. تناسب الرحلة القصيرة علاجات الزيارة الواحدة، وتحتاج التلبيسات وفينير الإيماكس إلى إقامة أطول، والزراعة إلى رحلتين على الأقل.",
  cities=["مسقط", "صلالة", "صحار", "نزوى", "صور", "البريمي", "مدينة أخرى"],
  fly="توجد رحلات مباشرة من مسقط إلى مطار سفنكس الدولي في الجيزة مع طيران السلام.", spx=True,
  days="عطلتك الجمعة والسبت، والعيادة مغلقة يوم الجمعة. فإذا سافرت الجمعة، يمكنك الفحص السبت، ثم متابعة العلاج في الأيام التالية حتى الخميس.",
  hours="مواعيد العيادة من 2 ظهرًا إلى 10 مساءً بتوقيت مصر، أي من 4 عصرًا إلى منتصف الليل بتوقيت عُمان في الشتاء.",
  own_h="رحلة قصيرة أم إقامة أسبوع؟",
  own="في رحلة قصيرة يمكن عادةً إجراء الفحص أو التبييض أو تنظيف الجير أو الحشوات أو فينير الكومبوزيت. وفي إقامة أطول يمكن التخطيط لعلاج العصب مع التلبيسة، أو لفينير الإيماكس، إذا سمحت حالتك بذلك. اسألنا عن عدد الأيام قبل الحجز، واترك يومًا إضافيًا في النهاية.",
  faq=[("كم سعر التلبيسة بالريال العماني؟", "تلبيسة الزيركون على سن طبيعي من 3,400 إلى 5,400 جنيه، أي نحو {3400} إلى {5400} ريالًا عمانيًا، حسب نوع الزيركون."),
       ("هل يمكن علاج العصب والتلبيسة في الرحلة نفسها؟", "قد يكون ذلك ممكنًا إذا كانت إقامتك كافية. ينتهي علاج أسنان كثيرة في زيارة واحدة، وتحتاج التلبيسة عادةً إلى زيارتين بعده. ويقرر الطبيب بعد الفحص والأشعة."),
       ("هل يتوفر موعد في المساء بعد وصول رحلتي؟", "تعمل العيادة حتى 10 مساءً من السبت إلى الخميس. أرسل لنا موعد وصولك على واتساب، ونخبرك بأقرب موعد متاح.")]),
}

def money(v, c):
    x = v / c["rate"]
    if c["dec"]: return f"{x:.0f}"
    return f"{round(x / 5) * 5:,}"

def egp(t):
    lo, hi, u = t[3], t[4], (" " + t[5] if t[5] else "")
    if hi is None: return f"يبدأ من {lo:,} جنيه{u}"
    return f"{lo:,} جنيه{u}" if lo == hi else f"من {lo:,} إلى {hi:,} جنيه{u}"

def local(t, c):
    lo, hi = t[3], t[4]
    return f"نحو {money(lo, c)}" + (f" إلى {money(hi, c)}" if hi and hi != lo else "") + f" {c['cur']}"

def esc(t): return html.escape(t, quote=False)
def opts(a): return "".join(f"<option>{x}</option>" for x in a)

CSS = """<style>
.gp{padding-bottom:0}.gp h2{font-size:clamp(23px,2.2vw,31px);line-height:1.4;margin:0 0 12px}
.gp-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:clamp(24px,4vw,64px);margin-top:32px}
.gp-form label{display:block;font-weight:500;margin-bottom:6px}
.gp-form select{font:inherit;width:100%;min-height:52px;padding:8px 12px;margin-bottom:20px;background:var(--ink-3);color:var(--cream);border:1px solid var(--gold-deep);border-radius:0;color-scheme:dark}
.gp-form select:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
.gp-out{border:1px solid var(--line);background:var(--ink-2);padding:clamp(20px,3vw,40px)}.gp-out h3{font-size:22px;margin:0}
.gp-out dl{margin:18px 0 26px}.gp-out dl div{display:grid;grid-template-columns:minmax(0,9em) minmax(0,1fr);gap:4px 16px;padding:12px 0;border-top:1px solid var(--line)}
.gp-out dt{color:var(--gold)}.gp-out dd{margin:0}.gp-out small{display:block;color:var(--muted);font-size:15px}
@media(max-width:820px){.gp-grid{grid-template-columns:minmax(0,1fr)}}
@media(max-width:480px){.gp-out dl div{grid-template-columns:minmax(0,1fr)}.gp-out .btn{width:100%}}
</style>"""
JS = """<script>(function(){var D=__D__,f=document.getElementById('gp-form'),o=document.getElementById('gp-out');
function draw(){var r=D.T[f.elements.t.selectedIndex];['n','trips','visits','price','cur','who'].forEach(function(k,i){o.querySelector('[data-o='+k+']').textContent=r[i]});
o.querySelector('a').href='https://wa.me/201033522085?text='+encodeURIComponent('السلام عليكم، أنا من '+D.name+' ('+f.elements.c.value+'). أرغب في الاستفسار عن: '+r[0]+'. شهر السفر: '+f.elements.m.value+'.')}
f.addEventListener('change',draw);f.addEventListener('submit',function(e){e.preventDefault()});draw()})();</script>"""
MONTHS = ["لم أحدد بعد", "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
TH = 'style="text-align:start;padding:10px 12px;border-bottom:1px solid var(--line);color:var(--gold)"'
TD = 'style="padding:10px 12px;border-bottom:1px solid var(--line)"'

def planner(c):
    rows = [[t[0], t[1], t[2], egp(t), local(t, c) + ". السعر المعتمد هو السعر بالجنيه المصري.", t[6]] for t in T]
    r = rows[0]
    row = lambda k, l, v, x="": f'<div><dt>{l}</dt><dd><span data-o="{k}">{v}</span>{x}</dd></div>'
    first = "https://wa.me/201033522085?text=" + urllib.parse.quote(f"السلام عليكم، أنا من {c['name']} وأرغب في الاستفسار عن علاج الأسنان.")
    return (CSS + '<section class="section gp" id="plan"><div class="wrap"><h2 class="display">خطط لرحلتك</h2><p class="lead">اختر العلاج لتعرف عدد الزيارات المعتاد والسعر المعلن. أما خطتك والسعر النهائي فيُكتبان بعد الفحص والأشعة في العيادة.</p>'
      f'<div class="gp-grid"><form class="gp-form" id="gp-form"><label for="gp-t">العلاج</label><select id="gp-t" name="t">{opts(t[0] for t in T)}</select><label for="gp-c">مدينتك</label><select id="gp-c" name="c">{opts(c["cities"])}</select><label for="gp-m">شهر السفر</label><select id="gp-m" name="m">{opts(MONTHS)}</select></form>'
      f'<div class="gp-out" id="gp-out" aria-live="polite"><h3 data-o="n">{r[0]}</h3><dl>' + row("trips", "الرحلات إلى مصر", r[1]) + row("visits", "الزيارات", r[2]) + row("price", "السعر", r[3], f'<small data-o="cur">{r[4]}</small>') + row("who", "من يعالجك", r[5]) +
      f'</dl><a class="btn btn-gold" href="{first}" target="_blank" rel="noopener">أرسلها عبر واتساب</a></div></div></div></section>'
      + JS.replace("__D__", json.dumps({"T": rows, "name": c["name"]}, ensure_ascii=False)))

def fill(t, c): return re.sub(r"\{(\d+)\}", lambda m: money(int(m[1]), c), t)

def body(c, faq):
    near = "ويبعد مطار سفنكس عن العيادة نحو 16 كم في خط مستقيم. " if c["spx"] else ""
    trs = "".join(f"<tr><td {TD}>{t[0]}</td><td {TD}>{egp(t)}</td><td {TD}>{local(t, c)}</td></tr>" for t in T)
    qs = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    return (f'<h2>الرحلة من {c["name"]}</h2><p>{c["fly"]} {near}تتغير جداول الرحلات، فراجع شركة الطيران قبل الحجز. (آخر مراجعة: 23 ديسمبر 2026)</p>'
      f'<h2>أي الأيام أختار؟</h2><p>{c["days"]}</p><p>{c["hours"]}</p>'
      f'<h2>{c["own_h"]}</h2><p>{c["own"]}</p>'
      f'<h2>الأسعار: {c["cur"]}</h2><div style="overflow-x:auto;margin:0 0 16px"><table style="width:100%;border-collapse:collapse;font-size:15px"><thead><tr><th {TH}>العلاج</th><th {TH}>السعر بالجنيه</th><th {TH}>تقريبًا</th></tr></thead><tbody>{trs}</tbody></table></div>'
      f'<p class="muted" style="font-size:.9em">تقديري بحسب متوسط سعر البنك المركزي المصري في 22 ديسمبر 2026. تدفع السعر بالجنيه المصري، وهو السعر نفسه للمرضى المقيمين في مصر. الفحص مع الأشعة 500 جنيه. <a href="dental-prices.html" {GOLD}>قائمة الأسعار كاملة</a></p>'
      '<h2>قبل السفر وبعد العودة</h2><p>أرسل مشكلتك ومواعيد سفرك وأي أشعة حديثة على واتساب، ونخبرك بعدد الزيارات المتوقع. وإذا أظهر الفحص حاجة إلى علاج إضافي، تحصل على الخطوات والسعر كتابةً أولًا، ولا يُضاف شيء دون موافقتك. وبعد عودتك راسلنا إن شعرت بشيء، وقد تحتاج بعض المشكلات إلى طبيب قريب منك.</p>'
      f'<h2>أسئلة القادمين من {c["name"]}</h2><div class="faq">{qs}</div>'
      '<p class="note">هذه الصفحة معلومات عامة وليست بديلًا عن الفحص. طبيبك يحدد ما يناسب حالتك.</p>'
      f'<h2>اقرأ أيضًا</h2><ul><li><a href="{HUB}.html">أسئلة القادمين من الخليج</a></li><li><a href="dental-implants-egypt-international-patients.html">زراعة الأسنان للمرضى من الخارج</a></li><li><a href="implant-dentist-6th-of-october.html">د. محمود عاطف، طبيب زراعة الأسنان</a></li><li><a href="endodontist-6th-of-october.html">د. مؤمن جبر، أخصائي علاج الجذور</a></li><li><a href="dr-shada-gamal.html">د. شذى جمال، أخصائية التركيبات والتجميل</a></li></ul>'
      f'<p class="muted" style="margin-top:28px"><time datetime="{DAY}">آخر تحديث: 24 ديسمبر 2026</time></p>')

def sub1(pat, rep, s, what):
    s, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    must(n == 1, what + " not found")
    return s

slug = lambda k: f"dental-treatment-egypt-{k}"
ALT = "".join(f'<link rel="alternate" hreflang="{c["code"]}" href="{SITE}{slug(k)}.html">\n' for k, c in C.items())
src = (root / f"{HUB}.html").read_text(encoding="utf-8")
MARK = "<!-- gulf-countries -->"
base = re.sub(MARK + ".*?" + MARK, "", src, flags=re.S)
for k, c in C.items():
    url, s = f"{SITE}{slug(k)}.html", base
    a = lambda t: html.escape(t, quote=True)
    lds = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)]
    faqld = next((x for x in lds if x.get("@type") == "FAQPage"), None); crumbs = next((x for x in lds if x.get("@type") == "BreadcrumbList"), None)
    must(faqld and crumbs, "structured data not found")
    faq = [(q, fill(t, c)) for q, t in c["faq"]]
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    s = sub1(r"<title>.*?</title>", f"<title>{esc(c['title'])}</title>", s, "title")
    for attr, val in (('name="description"', c["desc"]), ('property="og:title"', c["title"]), ('property="og:description"', c["desc"]), ('property="og:url"', url)):
        s = sub1(rf'<meta {attr} content="[^"]*">', f'<meta {attr} content="{a(val)}">', s, attr)
    s = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, "canonical")
    s = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', "", s)
    faqld.update({"@id": url + "#faq", "url": url, "name": c["h1"], "description": c["desc"], "inLanguage": c["code"], "datePublished": DAY, "dateModified": DAY,
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, t in faq]})
    crumbs["itemListElement"][-1].update(name=c["h1"], item=url)
    if "@id" in crumbs: crumbs["@id"] = url + "#breadcrumb"
    s = s.replace("</head>", ALT + "\n".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in (faqld, crumbs)) + "</head>", 1)
    s = sub1(r'<span aria-current="page">[^<]*</span>', f'<span aria-current="page">القادمون من {c["name"]}</span>', s, "breadcrumb")
    s = sub1(r'<h1 class="display h1">.*?</h1><p class="lead">.*?</p>', f'<h1 class="display h1">{esc(c["h1"])}</h1><p class="lead">{esc(c["lead"])}</p>', s, "heading")
    m = re.search(r'<div class="prose rv">.*?</div>\s*<aside', s, re.S); must(m, "article not found")
    s = s.replace(m[0], f'<div class="prose rv">{body(c, faq)}</div>\n<aside')
    anchor = '<section class="section"><div class="wrap detail">'
    must(s.count(anchor) == 1, "content section not found")
    s = re.sub(r'https://wa\.me/201033522085\?text=[^"]*', "https://wa.me/201033522085?text=" + urllib.parse.quote(f"السلام عليكم، أنا من {c['name']} ولدي سؤال عن علاج الأسنان. مدينتي: "), s)
    s = s.replace(anchor, planner(c) + anchor)
    (root / f"{slug(k)}.html").write_text(s, encoding="utf-8")

# Arabic Gulf questions page: the only page that links to them
links = MARK + '<h2>صفحة لكل دولة</h2><ul>' + "".join(f'<li><a href="{slug(k)}.html">{c["h1"]}</a></li>' for k, c in C.items()) + "</ul>" + MARK
i = base.find("<h2>صفحات مفيدة</h2>"); must(i > 0, "useful pages heading not found on the Gulf page")
(root / f"{HUB}.html").write_text(base[:i] + links + base[i:], encoding="utf-8")

p = root / "sitemap.xml"; s = p.read_text(encoding="utf-8")
if slug("oman") not in s:
    alts = "".join(f'<xhtml:link rel="alternate" hreflang="{c["code"]}" href="{SITE}{slug(k)}.html"/>' for k, c in C.items())
    must("</urlset>" in s, "sitemap end not found")
    p.write_text(s.replace("</urlset>", "\n".join(f"<url><loc>{SITE}{slug(k)}.html</loc><lastmod>{DAY}</lastmod>{alts}</url>" for k in C) + "\n</urlset>"), encoding="utf-8")
p = root / "llms.txt"; s = p.read_text(encoding="utf-8")
if slug("oman") not in s:
    m = re.search(rf"^.*{SITE}{HUB}\.html.*$", s, re.M); must(m, "llms.txt line not found")
    p.write_text(s.replace(m[0], m[0] + "".join(f"\n- [{c['h1']}]({SITE}{slug(k)}.html): {c['desc']}" for k, c in C.items()), 1), encoding="utf-8")
print("gulf country pages:", len(C))
