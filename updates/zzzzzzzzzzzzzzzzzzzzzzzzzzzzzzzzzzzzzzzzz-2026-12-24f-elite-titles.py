"""24 Dec 2026. Page titles and main headings no longer name the district; 6 October stays in the descriptions.
The four area pages (dentist in 6 October, Sheikh Zayed, Al Hosary, Mall of Arabia) keep their titles."""
import sys,os
ROOT=sys.argv[1] if len(sys.argv)>1 else "."
TABLE={
 "about.html": [
  [
   "<title>عن العيادة | إنهانسد لطب الأسنان – ويست جيت بيزنس هب</title>",
   "<title>عن العيادة | إنهانسد لطب الأسنان</title>"
  ],
  [
   "عيادة هادية… <span class=\"gold-text\">في قلب 6 أكتوبر</span></h1>",
   "عيادة هادية… <span class=\"gold-text\">تشعر فيها كأنك في بيتك</span></h1>"
  ]
 ],
 "clear-aligners.html": [
  [
   "<title>التقويم الشفاف في 6 أكتوبر قرب الشيخ زايد | إنهانسد</title>",
   "<title>التقويم الشفاف | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"التقويم الشفاف في 6 أكتوبر قرب الشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"التقويم الشفاف | إنهانسد\""
  ],
  [
   "التقويم الشفاف في 6 أكتوبر</h1>",
   "التقويم الشفاف</h1>"
  ]
 ],
 "contact.html": [
  [
   "<title>العنوان والتواصل | إنهانسد لطب الأسنان – 6 أكتوبر</title>",
   "<title>العنوان والتواصل | إنهانسد لطب الأسنان</title>"
  ],
  [
   "property=\"og:title\" content=\"العنوان والتواصل | إنهانسد لطب الأسنان – 6 أكتوبر\"",
   "property=\"og:title\" content=\"العنوان والتواصل | إنهانسد لطب الأسنان\""
  ]
 ],
 "cosmetic-dentistry.html": [
  [
   "<title>تجميل الأسنان في 6 أكتوبر قرب الشيخ زايد | إنهانسد</title>",
   "<title>تجميل الأسنان | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"تجميل الأسنان في 6 أكتوبر قرب الشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"تجميل الأسنان | إنهانسد\""
  ],
  [
   "تجميل الأسنان في 6 أكتوبر</h1>",
   "تجميل الأسنان</h1>"
  ]
 ],
 "cosmetic-fillings.html": [
  [
   "<title>حشو الأسنان في 6 أكتوبر | حشو تجميلي من 1,500 جنيه – إنهانسد</title>",
   "<title>حشو الأسنان | حشو تجميلي من 1,500 جنيه – إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"حشو الأسنان في 6 أكتوبر | حشو تجميلي من 1,500 جنيه – إنهانسد\"",
   "property=\"og:title\" content=\"حشو الأسنان | حشو تجميلي من 1,500 جنيه – إنهانسد\""
  ],
  [
   "حشو الأسنان في 6 أكتوبر</h1>",
   "حشو الأسنان</h1>"
  ]
 ],
 "dental-bridges.html": [
  [
   "<title>كوبري الأسنان في 6 أكتوبر: مين يناسبه وكوبري ولا زرعة؟ | إنهانسد</title>",
   "<title>كوبري الأسنان: مين يناسبه وكوبري ولا زرعة؟ | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"كوبري الأسنان في 6 أكتوبر: مين يناسبه وكوبري ولا زرعة؟ | إنهانسد\"",
   "property=\"og:title\" content=\"كوبري الأسنان: مين يناسبه وكوبري ولا زرعة؟ | إنهانسد\""
  ],
  [
   "\"headline\": \"كوبري الأسنان في 6 أكتوبر\"",
   "\"headline\": \"كوبري الأسنان: مين يناسبه وكوبري ولا زرعة؟ | إنهانسد\""
  ],
  [
   "كوبري الأسنان في 6 أكتوبر</h1>",
   "كوبري الأسنان</h1>"
  ]
 ],
 "dental-care-for-visitors-to-egypt.html": [
  [
   "<title>دكتور أسنان للسياح والزوار في القاهرة الكبرى | إنهانسد 6 أكتوبر</title>",
   "<title>دكتور أسنان للسياح والزوار في القاهرة الكبرى | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"دكتور أسنان للسياح والزوار في القاهرة الكبرى | إنهانسد 6 أكتوبر\"",
   "property=\"og:title\" content=\"دكتور أسنان للسياح والزوار في القاهرة الكبرى | إنهانسد\""
  ]
 ],
 "dental-crowns.html": [
  [
   "<title>طربوش زيركون في 6 أكتوبر من 3,400 جنيه | تلبيس الأسنان – إنهانسد</title>",
   "<title>طربوش زيركون من 3,400 جنيه | تلبيس الأسنان – إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"طربوش زيركون في 6 أكتوبر من 3,400 جنيه | تلبيس الأسنان – إنهانسد\"",
   "property=\"og:title\" content=\"طربوش زيركون من 3,400 جنيه | تلبيس الأسنان – إنهانسد\""
  ],
  [
   "تلبيس الأسنان (التيجان) في 6 أكتوبر</h1>",
   "تلبيس الأسنان (التيجان)</h1>"
  ]
 ],
 "dental-implant-cost.html": [
  [
   "<title>سعر زراعة الأسنان في مصر 2026: من 6,000 جنيه | إنهانسد 6 أكتوبر</title>",
   "<title>سعر زراعة الأسنان في مصر 2026: من 6,000 جنيه | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"سعر زراعة الأسنان في مصر 2026: من 6,000 جنيه | إنهانسد 6 أكتوبر\"",
   "property=\"og:title\" content=\"سعر زراعة الأسنان في مصر 2026: من 6,000 جنيه | إنهانسد\""
  ],
  [
   "\"headline\": \"سعر زراعة الأسنان في 6 أكتوبر: 4 فئات بأسعار واضحة\"",
   "\"headline\": \"سعر زراعة الأسنان في مصر 2026: من 6,000 جنيه | إنهانسد\""
  ],
  [
   "سعر زراعة الأسنان في 6 أكتوبر: 4 فئات بأسعار واضحة</h1>",
   "سعر زراعة الأسنان: 4 فئات بأسعار واضحة</h1>"
  ]
 ],
 "dental-implants.html": [
  [
   "<title>زراعة الأسنان في 6 أكتوبر والشيخ زايد | إنهانسد</title>",
   "<title>زراعة الأسنان | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"زراعة الأسنان في 6 أكتوبر والشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"زراعة الأسنان | إنهانسد\""
  ],
  [
   "زراعة الأسنان في 6 أكتوبر</h1>",
   "زراعة الأسنان</h1>"
  ]
 ],
 "dental-prices.html": [
  [
   "<title>أسعار علاج الأسنان 2026 في 6 أكتوبر: القائمة كاملة | إنهانسد</title>",
   "<title>أسعار علاج الأسنان 2026: القائمة كاملة | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"أسعار علاج الأسنان 2026 في 6 أكتوبر: القائمة كاملة | إنهانسد\"",
   "property=\"og:title\" content=\"أسعار علاج الأسنان 2026: القائمة كاملة | إنهانسد\""
  ]
 ],
 "dentures.html": [
  [
   "<title>طقم أسنان في 6 أكتوبر | كامل وجزئي – إنهانسد</title>",
   "<title>طقم أسنان | كامل وجزئي – إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"طقم أسنان في 6 أكتوبر | كامل وجزئي – إنهانسد\"",
   "property=\"og:title\" content=\"طقم أسنان | كامل وجزئي – إنهانسد\""
  ],
  [
   "\"headline\": \"طقم الأسنان في 6 أكتوبر: كامل وجزئي\"",
   "\"headline\": \"طقم أسنان | كامل وجزئي – إنهانسد\""
  ],
  [
   "طقم الأسنان الكامل والجزئي في 6 أكتوبر</h1>",
   "طقم الأسنان الكامل والجزئي</h1>"
  ]
 ],
 "doctors.html": [
  [
   "<title>أطباء عيادة إنهانسد لطب الأسنان – 6 أكتوبر</title>",
   "<title>أطباء عيادة إنهانسد لطب الأسنان</title>"
  ],
  [
   "property=\"og:title\" content=\"أطباء عيادة إنهانسد لطب الأسنان – 6 أكتوبر\"",
   "property=\"og:title\" content=\"أطباء عيادة إنهانسد لطب الأسنان\""
  ]
 ],
 "dr-ahmed-nasser.html": [
  [
   "<title>د. أحمد ناصر | دكتور أسنان وتبييض في 6 أكتوبر – إنهانسد</title>",
   "<title>د. أحمد ناصر | دكتور أسنان وتبييض – إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"د. أحمد ناصر | دكتور أسنان وتبييض في 6 أكتوبر – إنهانسد\"",
   "property=\"og:title\" content=\"د. أحمد ناصر | دكتور أسنان وتبييض – إنهانسد\""
  ],
  [
   "د. أحمد ناصر، دكتور أسنان في 6 أكتوبر</h1>",
   "د. أحمد ناصر، دكتور أسنان</h1>"
  ]
 ],
 "dr-shada-gamal.html": [
  [
   "<title>د. شذى جمال | أخصائية تركيبات وتجميل أسنان في 6 أكتوبر</title>",
   "<title>د. شذى جمال | أخصائية تركيبات وتجميل أسنان</title>"
  ],
  [
   "property=\"og:title\" content=\"د. شذى جمال | أخصائية تركيبات وتجميل أسنان في 6 أكتوبر\"",
   "property=\"og:title\" content=\"د. شذى جمال | أخصائية تركيبات وتجميل أسنان\""
  ],
  [
   "د. شذى جمال، أخصائية تركيبات وتجميل أسنان في 6 أكتوبر</h1>",
   "د. شذى جمال، أخصائية تركيبات وتجميل أسنان</h1>"
  ]
 ],
 "emergency-dental-care.html": [
  [
   "<title>طوارئ أسنان في 6 أكتوبر قرب الشيخ زايد | إنهانسد</title>",
   "<title>طوارئ أسنان | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"طوارئ أسنان في 6 أكتوبر قرب الشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"طوارئ أسنان | إنهانسد\""
  ],
  [
   "طوارئ أسنان في 6 أكتوبر والشيخ زايد</h1>",
   "طوارئ أسنان</h1>"
  ]
 ],
 "en/about.html": [
  [
   "<title>About Enhanced Dental Clinic | Westgate, 6th of October</title>",
   "<title>About Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"About Enhanced Dental Clinic | Westgate, 6th of October\"",
   "property=\"og:title\" content=\"About Enhanced Dental Clinic\""
  ],
  [
   "A calm clinic in <i class=\"lat-accent\">the heart of 6th of October.</i></h1>",
   "A calm clinic, <i class=\"lat-accent\">designed around you.</i></h1>"
  ]
 ],
 "en/clear-aligners.html": [
  [
   "<title>Clear Aligners in 6th of October, near Sheikh Zayed | Enhanced</title>",
   "<title>Clear Aligners | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Clear Aligners in 6th of October, near Sheikh Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Clear Aligners | Enhanced Dental Clinic\""
  ],
  [
   "Clear Aligners in 6th of October</h1>",
   "Clear Aligners</h1>"
  ]
 ],
 "en/contact.html": [
  [
   "<title>Contact &amp; Directions | Enhanced Dental, 6th of October</title>",
   "<title>Contact &amp; Directions | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Contact &amp; Directions | Enhanced Dental, 6th of October\"",
   "property=\"og:title\" content=\"Contact &amp; Directions | Enhanced Dental Clinic\""
  ]
 ],
 "en/cosmetic-dentistry.html": [
  [
   "<title>Cosmetic Dentist, 6th of October near Sheikh Zayed | Enhanced</title>",
   "<title>Cosmetic Dentistry | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Cosmetic Dentist, 6th of October near Sheikh Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Cosmetic Dentistry | Enhanced Dental Clinic\""
  ],
  [
   "Cosmetic Dentistry in 6th of October</h1>",
   "Cosmetic Dentistry</h1>"
  ]
 ],
 "en/cosmetic-fillings.html": [
  [
   "<title>Tooth Fillings in 6th of October from EGP 1,500 | Enhanced</title>",
   "<title>Tooth Fillings from EGP 1,500 | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Tooth Fillings in 6th of October from EGP 1,500 | Enhanced\"",
   "property=\"og:title\" content=\"Tooth Fillings from EGP 1,500 | Enhanced Dental Clinic\""
  ],
  [
   "Tooth Fillings in 6th of October</h1>",
   "Tooth Fillings</h1>"
  ]
 ],
 "en/dental-bridges.html": [
  [
   "<title>Dental Bridge in 6th of October | Enhanced Dental Clinic</title>",
   "<title>Dental Bridges | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Dental Bridge in 6th of October | Enhanced Dental Clinic\"",
   "property=\"og:title\" content=\"Dental Bridges | Enhanced Dental Clinic\""
  ],
  [
   "\"headline\": \"Dental Bridges in 6th of October\"",
   "\"headline\": \"Dental Bridges | Enhanced Dental Clinic\""
  ],
  [
   "Dental Bridges in 6th of October</h1>",
   "Dental Bridges</h1>"
  ]
 ],
 "en/dental-care-for-visitors-to-egypt.html": [
  [
   "<title>Dentist for Tourists in Greater Cairo | Enhanced, 6th of October</title>",
   "<title>Dentist for Tourists in Greater Cairo | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Dentist for Tourists in Greater Cairo | Enhanced, 6th of October\"",
   "property=\"og:title\" content=\"Dentist for Tourists in Greater Cairo | Enhanced Dental Clinic\""
  ]
 ],
 "en/dental-crowns.html": [
  [
   "<title>Dental Crowns in 6th of October: Zirconia from EGP 3,400</title>",
   "<title>Zirconia Dental Crowns from EGP 3,400 | Enhanced</title>"
  ],
  [
   "property=\"og:title\" content=\"Dental Crowns in 6th of October: Zirconia from EGP 3,400\"",
   "property=\"og:title\" content=\"Zirconia Dental Crowns from EGP 3,400 | Enhanced\""
  ],
  [
   "Dental Crowns in 6th of October</h1>",
   "Dental Crowns</h1>"
  ]
 ],
 "en/dental-implant-cost.html": [
  [
   "Dental Implant Cost in 6th of October: 4 Options, Clear Prices</h1>",
   "Dental Implant Cost: 4 Options, Clear Prices</h1>"
  ]
 ],
 "en/dental-implants.html": [
  [
   "<title>Dental Implants in 6th of October & Sheikh Zayed | Enhanced</title>",
   "<title>Dental Implants | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Dental Implants in 6th of October & Sheikh Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Dental Implants | Enhanced Dental Clinic\""
  ],
  [
   "Dental Implants in 6th of October</h1>",
   "Dental Implants</h1>"
  ]
 ],
 "en/dental-prices.html": [
  [
   "<title>Dental Prices in Egypt 2026: 6th of October Clinic | Enhanced</title>",
   "<title>Dental Prices in Egypt 2026: The Full List | Enhanced</title>"
  ],
  [
   "property=\"og:title\" content=\"Dental Prices in Egypt 2026: 6th of October Clinic | Enhanced\"",
   "property=\"og:title\" content=\"Dental Prices in Egypt 2026: The Full List | Enhanced\""
  ]
 ],
 "en/dentures.html": [
  [
   "<title>Dentures in 6th of October | Full &amp; Partial – Enhanced</title>",
   "<title>Dentures | Full &amp; Partial – Enhanced</title>"
  ],
  [
   "property=\"og:title\" content=\"Dentures in 6th of October | Full &amp; Partial – Enhanced\"",
   "property=\"og:title\" content=\"Dentures | Full &amp; Partial – Enhanced\""
  ],
  [
   "\"headline\": \"Dentures in 6th of October: Full and Partial\"",
   "\"headline\": \"Dentures | Full & Partial – Enhanced\""
  ],
  [
   "Full and Partial Dentures in 6th of October</h1>",
   "Full and Partial Dentures</h1>"
  ]
 ],
 "en/doctors.html": [
  [
   "<title>Our Dentists in 6th of October | Enhanced Dental Clinic</title>",
   "<title>Our Dentists | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Our Dentists in 6th of October | Enhanced Dental Clinic\"",
   "property=\"og:title\" content=\"Our Dentists | Enhanced Dental Clinic\""
  ]
 ],
 "en/dr-ahmed-nasser.html": [
  [
   "<title>Dr. Ahmed Nasser | Dentist &amp; Whitening, 6th of October</title>",
   "<title>Dr. Ahmed Nasser | Dentist &amp; Whitening</title>"
  ],
  [
   "property=\"og:title\" content=\"Dr. Ahmed Nasser | Dentist &amp; Whitening, 6th of October\"",
   "property=\"og:title\" content=\"Dr. Ahmed Nasser | Dentist &amp; Whitening\""
  ],
  [
   "Dr. Ahmed Nasser, Dentist in 6th of October</h1>",
   "Dr. Ahmed Nasser, Dentist</h1>"
  ]
 ],
 "en/dr-shada-gamal.html": [
  [
   "<title>Dr. Shada Gamal | Prosthodontist in 6th of October</title>",
   "<title>Dr. Shada Gamal | Prosthodontist</title>"
  ],
  [
   "property=\"og:title\" content=\"Dr. Shada Gamal | Prosthodontist in 6th of October\"",
   "property=\"og:title\" content=\"Dr. Shada Gamal | Prosthodontist\""
  ],
  [
   "Dr. Shada Gamal, Prosthodontist in 6th of October</h1>",
   "Dr. Shada Gamal, Prosthodontist</h1>"
  ]
 ],
 "en/emergency-dental-care.html": [
  [
   "<title>Emergency Dentist, 6th of October near Zayed | Enhanced</title>",
   "<title>Emergency Dentist | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Emergency Dentist, 6th of October near Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Emergency Dentist | Enhanced Dental Clinic\""
  ],
  [
   "Emergency Dentist in 6th of October &amp; Sheikh Zayed</h1>",
   "Emergency Dentist</h1>"
  ]
 ],
 "en/endodontist-6th-of-october.html": [
  [
   "<title>Endodontist in 6th of October, near Sheikh Zayed | Dr. Gabr</title>",
   "<title>Specialist Endodontist | Dr. Momen Gabr</title>"
  ],
  [
   "property=\"og:title\" content=\"Endodontist in 6th of October, near Sheikh Zayed | Dr. Gabr\"",
   "property=\"og:title\" content=\"Specialist Endodontist | Dr. Momen Gabr\""
  ],
  [
   "\"headline\": \"Endodontist in 6th of October: Specialist Root Canal Care\"",
   "\"headline\": \"Specialist Endodontist | Dr. Momen Gabr\""
  ],
  [
   "Endodontist in 6th of October: Specialist Root Canal Care</h1>",
   "Endodontist: Specialist Root Canal Care</h1>"
  ]
 ],
 "en/english-speaking-dentist-6th-of-october.html": [
  [
   "<title>English-Speaking Dentist in 6th of October | Enhanced</title>",
   "<title>English-Speaking Dentist | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"English-Speaking Dentist in 6th of October | Enhanced\"",
   "property=\"og:title\" content=\"English-Speaking Dentist | Enhanced Dental Clinic\""
  ],
  [
   "\"headline\": \"English-Speaking Dentist in 6th of October\"",
   "\"headline\": \"English-Speaking Dentist | Enhanced Dental Clinic\""
  ]
 ],
 "en/extractions-wisdom-teeth.html": [
  [
   "<title>Wisdom Tooth Removal in 6th of October | Enhanced</title>",
   "<title>Tooth Extraction &amp; Wisdom Teeth | Enhanced</title>"
  ],
  [
   "property=\"og:title\" content=\"Wisdom Tooth Removal in 6th of October | Enhanced\"",
   "property=\"og:title\" content=\"Tooth Extraction &amp; Wisdom Teeth | Enhanced\""
  ],
  [
   "Tooth Extraction &amp; Wisdom Teeth in 6th of October</h1>",
   "Tooth Extraction &amp; Wisdom Teeth</h1>"
  ]
 ],
 "en/gallery.html": [
  [
   "<title>Before &amp; After Smiles | Enhanced Dental, 6th of October</title>",
   "<title>Before &amp; After Smiles | Enhanced Dental</title>"
  ],
  [
   "property=\"og:title\" content=\"Before &amp; After Smiles | Enhanced Dental, 6th of October\"",
   "property=\"og:title\" content=\"Before &amp; After Smiles | Enhanced Dental\""
  ]
 ],
 "en/general-dentistry.html": [
  [
   "<title>General Dentist in 6th of October | Enhanced Dental Clinic</title>",
   "<title>General Dentistry | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"General Dentist in 6th of October | Enhanced Dental Clinic\"",
   "property=\"og:title\" content=\"General Dentistry | Enhanced Dental Clinic\""
  ],
  [
   "General Dentistry in 6th of October</h1>",
   "General Dentistry</h1>"
  ]
 ],
 "en/gum-treatment.html": [
  [
   "<title>Gum Treatment in 6th of October, near Sheikh Zayed | Enhanced</title>",
   "<title>Gum Treatment | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Gum Treatment in 6th of October, near Sheikh Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Gum Treatment | Enhanced Dental Clinic\""
  ],
  [
   "Gum Disease Treatment in 6th of October</h1>",
   "Gum Disease Treatment</h1>"
  ]
 ],
 "en/hollywood-smile.html": [
  [
   "<title>Hollywood Smile in 6th of October, near Sheikh Zayed | Enhanced</title>",
   "<title>Hollywood Smile | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Hollywood Smile in 6th of October, near Sheikh Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Hollywood Smile | Enhanced Dental Clinic\""
  ],
  [
   "Hollywood Smile in 6th of October</h1>",
   "Hollywood Smile</h1>"
  ]
 ],
 "en/how-to-choose-a-dentist-6th-of-october.html": [
  [
   "<title>Best Dental Clinic in 6th of October? How to Choose (2026 Guide)</title>",
   "<title>How to Choose a Dentist: 2026 Guide | Enhanced</title>"
  ],
  [
   "property=\"og:title\" content=\"Best Dental Clinic in 6th of October? How to Choose (2026 Guide)\"",
   "property=\"og:title\" content=\"How to Choose a Dentist: 2026 Guide | Enhanced\""
  ],
  [
   "\"headline\": \"Best Dentist in 6th of October: How to Choose (7 Things to Check)\"",
   "\"headline\": \"How to Choose a Dentist: 2026 Guide | Enhanced\""
  ],
  [
   "Best Dentist in 6th of October: How to Choose (7 Things to Check)</h1>",
   "How to Choose a Dentist: 7 Things to Check</h1>"
  ]
 ],
 "en/implant-dentist-6th-of-october.html": [
  [
   "<title>Implant Dentist near Sheikh Zayed, 6th of October | Dr. Atef</title>",
   "<title>Implant Dentist | Dr. Mahmoud Atef</title>"
  ],
  [
   "property=\"og:title\" content=\"Implant Dentist near Sheikh Zayed, 6th of October | Dr. Atef\"",
   "property=\"og:title\" content=\"Implant Dentist | Dr. Mahmoud Atef\""
  ],
  [
   "\"headline\": \"Implant Dentist in 6th of October\"",
   "\"headline\": \"Implant Dentist | Dr. Mahmoud Atef\""
  ],
  [
   "Implant Dentist in 6th of October, near Sheikh Zayed</h1>",
   "Implant Dentist</h1>"
  ]
 ],
 "en/index.html": [
  [
   "<title>Dentist in 6th of October | Enhanced Dental Clinic, Westgate</title>",
   "<title>Enhanced Dental Clinic | Dentistry, Refined</title>"
  ],
  [
   "property=\"og:title\" content=\"Dentist in 6th of October | Enhanced Dental Clinic, Westgate\"",
   "property=\"og:title\" content=\"Enhanced Dental Clinic | Dentistry, Refined\""
  ],
  [
   "<span class=\"eyebrow hero-label\" style=\"display:flex;margin:0 0 18px\">Enhanced Dental Clinic · 6th of October</span> Smiles, <i class=\"lat-accent\">refined.</i></h1>",
   "<span class=\"eyebrow hero-label\" style=\"display:flex;margin:0 0 18px\">Enhanced Dental Clinic</span> Smiles, <i class=\"lat-accent\">refined.</i></h1>"
  ]
 ],
 "en/kids-dentistry.html": [
  [
   "<title>Children's Dentist, 6th of October near Zayed | Enhanced</title>",
   "<title>Children's Dentist | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Children&#x27;s Dentist, 6th of October near Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Children's Dentist | Enhanced Dental Clinic\""
  ],
  [
   "Children&#x27;s Dentist in 6th of October</h1>",
   "Children&#x27;s Dentist</h1>"
  ]
 ],
 "en/orthodontics.html": [
  [
   "<title>Braces &amp; Orthodontist, 6th of October near Zayed | Enhanced</title>",
   "<title>Braces &amp; Orthodontist | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Braces &amp; Orthodontist, 6th of October near Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Braces &amp; Orthodontist | Enhanced Dental Clinic\""
  ],
  [
   "Braces &amp; Orthodontics in 6th of October</h1>",
   "Braces &amp; Orthodontics</h1>"
  ]
 ],
 "en/patient-reviews.html": [
  [
   "<title>Patient Reviews | Enhanced Dental Clinic, 6th of October</title>",
   "<title>Patient Reviews | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Patient Reviews | Enhanced Dental Clinic, 6th of October\"",
   "property=\"og:title\" content=\"Patient Reviews | Enhanced Dental Clinic\""
  ]
 ],
 "en/root-canal-retreatment.html": [
  [
   "<title>Root Canal Retreatment, 6th of October &amp; near Sheikh Zayed</title>",
   "<title>Root Canal Retreatment | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Root Canal Retreatment, 6th of October &amp; near Sheikh Zayed\"",
   "property=\"og:title\" content=\"Root Canal Retreatment | Enhanced Dental Clinic\""
  ],
  [
   "\"Pain or swelling around a tooth that already had a root canal? How root canal retreatment works, how many visits it takes, and when it is the right choice.\"",
   "\"Pain around a tooth that already had a root canal? How retreatment works, how many visits it takes and when it is right. Enhanced, 6th of October.\""
  ]
 ],
 "en/root-canal-treatment.html": [
  [
   "<title>Root Canal in 6th of October, near Sheikh Zayed | Enhanced</title>",
   "<title>Root Canal Treatment | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Root Canal in 6th of October, near Sheikh Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Root Canal Treatment | Enhanced Dental Clinic\""
  ],
  [
   "Root Canal Treatment in 6th of October</h1>",
   "Root Canal Treatment</h1>"
  ]
 ],
 "en/scaling-and-polishing.html": [
  [
   "<title>Teeth Cleaning in 6th of October, near Sheikh Zayed | Enhanced</title>",
   "<title>Teeth Cleaning | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Teeth Cleaning in 6th of October, near Sheikh Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Teeth Cleaning | Enhanced Dental Clinic\""
  ],
  [
   "Scaling &amp; Polishing in 6th of October</h1>",
   "Scaling &amp; Polishing</h1>"
  ]
 ],
 "en/scaling-cost.html": [
  [
   "<title>Teeth Scaling Cost in 6th of October (2026): EGP 700–1,000</title>",
   "<title>Teeth Scaling Cost (2026): EGP 700–1,000 | Enhanced</title>"
  ],
  [
   "property=\"og:title\" content=\"Teeth Scaling Cost in 6th of October (2026): EGP 700–1,000\"",
   "property=\"og:title\" content=\"Teeth Scaling Cost (2026): EGP 700–1,000 | Enhanced\""
  ]
 ],
 "en/teeth-whitening.html": [
  [
   "<title>Teeth Whitening in 6th of October | Dr. Ahmed Nasser</title>",
   "<title>Teeth Whitening | Dr. Ahmed Nasser</title>"
  ],
  [
   "property=\"og:title\" content=\"Teeth Whitening in 6th of October | Dr. Ahmed Nasser\"",
   "property=\"og:title\" content=\"Teeth Whitening | Dr. Ahmed Nasser\""
  ],
  [
   "Teeth Whitening in 6th of October</h1>",
   "Teeth Whitening</h1>"
  ]
 ],
 "en/treatments.html": [
  [
   "<title>Dental Treatments in 6th of October | A Specialist for Each</title>",
   "<title>Dental Treatments | A Specialist for Each</title>"
  ],
  [
   "property=\"og:title\" content=\"Dental Treatments in 6th of October | A Specialist for Each\"",
   "property=\"og:title\" content=\"Dental Treatments | A Specialist for Each\""
  ]
 ],
 "en/veneers-cost.html": [
  [
   "<title>Veneer Cost in Egypt, 6th of October: From EGP 2,500</title>",
   "<title>Veneer Cost in Egypt: From EGP 2,500 | Enhanced</title>"
  ],
  [
   "property=\"og:title\" content=\"Veneer Cost in Egypt, 6th of October: From EGP 2,500\"",
   "property=\"og:title\" content=\"Veneer Cost in Egypt: From EGP 2,500 | Enhanced\""
  ]
 ],
 "en/veneers.html": [
  [
   "<title>Veneers in 6th of October &amp; Sheikh Zayed | Enhanced</title>",
   "<title>Veneers | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Veneers in 6th of October &amp; Sheikh Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Veneers | Enhanced Dental Clinic\""
  ],
  [
   "Veneers &amp; Smile Design in 6th of October</h1>",
   "Veneers &amp; Smile Design</h1>"
  ]
 ],
 "en/whitening-cost.html": [
  [
   "<title>Teeth Whitening Price, 6th of October: From EGP 3,000 | Enhanced</title>",
   "<title>Teeth Whitening Price: From EGP 3,000 | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Teeth Whitening Price, 6th of October: From EGP 3,000 | Enhanced\"",
   "property=\"og:title\" content=\"Teeth Whitening Price: From EGP 3,000 | Enhanced Dental Clinic\""
  ],
  [
   "\"headline\": \"Teeth Whitening Cost in 6th of October: From EGP 3,000\"",
   "\"headline\": \"Teeth Whitening Price: From EGP 3,000 | Enhanced Dental Clinic\""
  ],
  [
   "Teeth Whitening Cost in 6th of October</h1>",
   "Teeth Whitening Cost</h1>"
  ]
 ],
 "en/wisdom-tooth-removal.html": [
  [
   "<title>Wisdom Tooth Removal, 6th of October near Zayed | Enhanced</title>",
   "<title>Wisdom Tooth Removal | Enhanced Dental Clinic</title>"
  ],
  [
   "property=\"og:title\" content=\"Wisdom Tooth Removal, 6th of October near Zayed | Enhanced\"",
   "property=\"og:title\" content=\"Wisdom Tooth Removal | Enhanced Dental Clinic\""
  ],
  [
   "\"headline\": \"Wisdom Tooth Removal in 6th of October\"",
   "\"headline\": \"Wisdom Tooth Removal | Enhanced Dental Clinic\""
  ],
  [
   "Wisdom Tooth Removal in 6th of October</h1>",
   "Wisdom Tooth Removal</h1>"
  ]
 ],
 "endodontist-6th-of-october.html": [
  [
   "<title>أخصائي علاج عصب وجذور في 6 أكتوبر قرب الشيخ زايد | د. مؤمن جبر</title>",
   "<title>أخصائي علاج عصب وجذور | د. مؤمن جبر</title>"
  ],
  [
   "property=\"og:title\" content=\"أخصائي علاج عصب وجذور في 6 أكتوبر قرب الشيخ زايد | د. مؤمن جبر\"",
   "property=\"og:title\" content=\"أخصائي علاج عصب وجذور | د. مؤمن جبر\""
  ],
  [
   "\"headline\": \"أخصائي علاج جذور في 6 أكتوبر\"",
   "\"headline\": \"أخصائي علاج عصب وجذور | د. مؤمن جبر\""
  ],
  [
   "أخصائي علاج جذور في 6 أكتوبر</h1>",
   "أخصائي علاج جذور</h1>"
  ]
 ],
 "english-speaking-dentist-6th-of-october.html": [
  [
   "<title>دكتور أسنان بيتكلم إنجليزي في 6 أكتوبر والشيخ زايد | إنهانسد</title>",
   "<title>دكتور أسنان بيتكلم إنجليزي | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"دكتور أسنان بيتكلم إنجليزي في 6 أكتوبر والشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"دكتور أسنان بيتكلم إنجليزي | إنهانسد\""
  ],
  [
   "\"headline\": \"دكتور أسنان بيتكلم إنجليزي في 6 أكتوبر\"",
   "\"headline\": \"دكتور أسنان بيتكلم إنجليزي | إنهانسد\""
  ]
 ],
 "extractions-wisdom-teeth.html": [
  [
   "<title>خلع ضرس العقل وخلع الأسنان في 6 أكتوبر | أشعة أولًا – إنهانسد</title>",
   "<title>خلع ضرس العقل وخلع الأسنان | أشعة أولًا – إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"خلع ضرس العقل وخلع الأسنان في 6 أكتوبر | أشعة أولًا – إنهانسد\"",
   "property=\"og:title\" content=\"خلع ضرس العقل وخلع الأسنان | أشعة أولًا – إنهانسد\""
  ],
  [
   "خلع الأسنان وضروس العقل في 6 أكتوبر</h1>",
   "خلع الأسنان وضروس العقل</h1>"
  ]
 ],
 "gallery.html": [
  [
   "<title>صور قبل وبعد تجميل الأسنان | إنهانسد لطب الأسنان – 6 أكتوبر</title>",
   "<title>صور قبل وبعد تجميل الأسنان | إنهانسد لطب الأسنان</title>"
  ],
  [
   "property=\"og:title\" content=\"صور قبل وبعد تجميل الأسنان | إنهانسد لطب الأسنان – 6 أكتوبر\"",
   "property=\"og:title\" content=\"صور قبل وبعد تجميل الأسنان | إنهانسد لطب الأسنان\""
  ]
 ],
 "general-dentistry.html": [
  [
   "<title>دكتور أسنان عام في 6 أكتوبر | كشف وحشو وتنظيف – إنهانسد</title>",
   "<title>طب الأسنان العام | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"دكتور أسنان عام في 6 أكتوبر | كشف وحشو وتنظيف – إنهانسد\"",
   "property=\"og:title\" content=\"طب الأسنان العام | إنهانسد\""
  ],
  [
   "طب الأسنان العام في 6 أكتوبر</h1>",
   "طب الأسنان العام</h1>"
  ]
 ],
 "gum-treatment.html": [
  [
   "<title>علاج اللثة في 6 أكتوبر قرب الشيخ زايد | نزيف والتهاب – إنهانسد</title>",
   "<title>علاج اللثة | نزيف والتهاب – إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"علاج اللثة في 6 أكتوبر قرب الشيخ زايد | نزيف والتهاب – إنهانسد\"",
   "property=\"og:title\" content=\"علاج اللثة | نزيف والتهاب – إنهانسد\""
  ],
  [
   "علاج اللثة والتهاب اللثة في 6 أكتوبر</h1>",
   "علاج اللثة والتهاب اللثة</h1>"
  ]
 ],
 "hollywood-smile.html": [
  [
   "<title>ابتسامة هوليود في 6 أكتوبر قرب الشيخ زايد | إنهانسد</title>",
   "<title>ابتسامة هوليود | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"ابتسامة هوليود في 6 أكتوبر قرب الشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"ابتسامة هوليود | إنهانسد\""
  ],
  [
   "ابتسامة هوليود في 6 أكتوبر</h1>",
   "ابتسامة هوليود</h1>"
  ]
 ],
 "how-to-choose-a-dentist-6th-of-october.html": [
  [
   "<title>أفضل عيادة أسنان في 6 أكتوبر؟ إزاي تختار (دليل 2026)</title>",
   "<title>إزاي تختار عيادة الأسنان؟ دليل 2026 | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"أفضل عيادة أسنان في 6 أكتوبر؟ إزاي تختار (دليل 2026)\"",
   "property=\"og:title\" content=\"إزاي تختار عيادة الأسنان؟ دليل 2026 | إنهانسد\""
  ],
  [
   "\"headline\": \"أفضل عيادة أسنان في 6 أكتوبر: إزاي تختار؟ 7 حاجات تتأكد منها\"",
   "\"headline\": \"إزاي تختار عيادة الأسنان؟ دليل 2026 | إنهانسد\""
  ],
  [
   "أفضل عيادة أسنان في 6 أكتوبر: إزاي تختار؟ 7 حاجات تتأكد منها</h1>",
   "إزاي تختار عيادة الأسنان؟ 7 حاجات تتأكد منها</h1>"
  ]
 ],
 "implant-dentist-6th-of-october.html": [
  [
   "<title>دكتور زراعة أسنان قريب من الشيخ زايد | د. محمود عاطف، 6 أكتوبر</title>",
   "<title>دكتور زراعة أسنان | د. محمود عاطف</title>"
  ],
  [
   "property=\"og:title\" content=\"دكتور زراعة أسنان قريب من الشيخ زايد | د. محمود عاطف، 6 أكتوبر\"",
   "property=\"og:title\" content=\"دكتور زراعة أسنان | د. محمود عاطف\""
  ],
  [
   "\"headline\": \"دكتور زراعة أسنان في 6 أكتوبر\"",
   "\"headline\": \"دكتور زراعة أسنان | د. محمود عاطف\""
  ],
  [
   "دكتور زراعة أسنان في 6 أكتوبر، قريب من الشيخ زايد</h1>",
   "دكتور زراعة أسنان</h1>"
  ]
 ],
 "index.html": [
  [
   "<title>دكتور أسنان في 6 أكتوبر | عيادة إنهانسد لطب الأسنان</title>",
   "<title>عيادة إنهانسد لطب الأسنان | دقة في كل تفصيلة</title>"
  ],
  [
   "property=\"og:title\" content=\"دكتور أسنان في 6 أكتوبر | عيادة إنهانسد لطب الأسنان\"",
   "property=\"og:title\" content=\"عيادة إنهانسد لطب الأسنان | دقة في كل تفصيلة\""
  ],
  [
   "<span class=\"eyebrow hero-label\" style=\"display:flex;margin:0 0 18px\">عيادة إنهانسد لطب الأسنان · 6 أكتوبر</span> ابتسامتك…<br><span class=\"gold-text\">بتفاصيل أدق</span></h1>",
   "<span class=\"eyebrow hero-label\" style=\"display:flex;margin:0 0 18px\">عيادة إنهانسد لطب الأسنان</span> ابتسامتك…<br><span class=\"gold-text\">بتفاصيل أدق</span></h1>"
  ]
 ],
 "kids-dentistry.html": [
  [
   "<title>دكتور أسنان أطفال في 6 أكتوبر قرب الشيخ زايد | إنهانسد</title>",
   "<title>دكتور أسنان أطفال | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"دكتور أسنان أطفال في 6 أكتوبر قرب الشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"دكتور أسنان أطفال | إنهانسد\""
  ],
  [
   "دكتور أسنان أطفال في 6 أكتوبر</h1>",
   "دكتور أسنان أطفال</h1>"
  ]
 ],
 "orthodontics.html": [
  [
   "<title>دكتور تقويم أسنان في 6 أكتوبر قرب الشيخ زايد | إنهانسد</title>",
   "<title>دكتور تقويم أسنان | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"دكتور تقويم أسنان في 6 أكتوبر قرب الشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"دكتور تقويم أسنان | إنهانسد\""
  ],
  [
   "تقويم الأسنان في 6 أكتوبر</h1>",
   "تقويم الأسنان</h1>"
  ]
 ],
 "patient-reviews.html": [
  [
   "<title>آراء المرضى | عيادة إنهانسد لطب الأسنان، 6 أكتوبر</title>",
   "<title>آراء المرضى | عيادة إنهانسد لطب الأسنان</title>"
  ],
  [
   "property=\"og:title\" content=\"آراء المرضى | عيادة إنهانسد لطب الأسنان، 6 أكتوبر\"",
   "property=\"og:title\" content=\"آراء المرضى | عيادة إنهانسد لطب الأسنان\""
  ]
 ],
 "root-canal-cost.html": [
  [
   "<title>سعر حشو العصب في مصر 2026: من 3,000 جنيه | إنهانسد 6 أكتوبر</title>",
   "<title>سعر حشو العصب في مصر 2026: من 3,000 جنيه | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"سعر حشو العصب في مصر 2026: من 3,000 جنيه | إنهانسد 6 أكتوبر\"",
   "property=\"og:title\" content=\"سعر حشو العصب في مصر 2026: من 3,000 جنيه | إنهانسد\""
  ],
  [
   "\"headline\": \"سعر حشو العصب في 6 أكتوبر 2026: يبدأ من 3,000 جنيه\"",
   "\"headline\": \"سعر حشو العصب في مصر 2026: من 3,000 جنيه | إنهانسد\""
  ],
  [
   "كم سعر حشو العصب في 6 أكتوبر؟</h1>",
   "كم سعر حشو العصب؟</h1>"
  ]
 ],
 "root-canal-retreatment.html": [
  [
   "<title>إعادة حشو العصب في 6 أكتوبر قرب الشيخ زايد | إنهانسد</title>",
   "<title>إعادة حشو العصب | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"إعادة حشو العصب في 6 أكتوبر قرب الشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"إعادة حشو العصب | إنهانسد\""
  ],
  [
   "إعادة حشو العصب في 6 أكتوبر: لما السن المتحشي يرجع يوجع</h1>",
   "إعادة حشو العصب: لما السن المتحشي يرجع يوجع</h1>"
  ],
  [
   "\"ألم أو ورم في سن متحشي عصب قبل كده؟ إزاي بتتعمل إعادة حشو العصب، بتاخد كام جلسة، وإمتى تكون هي الاختيار الصح.\"",
   "\"ألم أو ورم في سن متحشي عصب قبل كده؟ إزاي بتتعمل إعادة حشو العصب، بتاخد كام جلسة، وإمتى تكون هي الاختيار الصح. في إنهانسد، 6 أكتوبر.\""
  ]
 ],
 "root-canal-treatment.html": [
  [
   "<title>حشو العصب في 6 أكتوبر قرب الشيخ زايد | أخصائي جذور – إنهانسد</title>",
   "<title>حشو العصب | أخصائي جذور – إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"حشو العصب في 6 أكتوبر قرب الشيخ زايد | أخصائي جذور – إنهانسد\"",
   "property=\"og:title\" content=\"حشو العصب | أخصائي جذور – إنهانسد\""
  ],
  [
   "حشو العصب في 6 أكتوبر</h1>",
   "حشو العصب</h1>"
  ]
 ],
 "scaling-and-polishing.html": [
  [
   "<title>تنظيف الأسنان والجير في 6 أكتوبر قرب الشيخ زايد | إنهانسد</title>",
   "<title>تنظيف الأسنان والجير | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"تنظيف الأسنان والجير في 6 أكتوبر قرب الشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"تنظيف الأسنان والجير | إنهانسد\""
  ],
  [
   "تنظيف الجير في 6 أكتوبر</h1>",
   "تنظيف الجير</h1>"
  ]
 ],
 "scaling-cost.html": [
  [
   "<title>سعر تنظيف الجير في 6 أكتوبر 2026: من 700 لـ 1,000 جنيه | إنهانسد</title>",
   "<title>سعر تنظيف الجير 2026: من 700 لـ 1,000 جنيه | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"سعر تنظيف الجير في 6 أكتوبر 2026: من 700 لـ 1,000 جنيه | إنهانسد\"",
   "property=\"og:title\" content=\"سعر تنظيف الجير 2026: من 700 لـ 1,000 جنيه | إنهانسد\""
  ],
  [
   "تنظيف الجير بكام في 6 أكتوبر؟ السعر وإيه اللي بيحدده</h1>",
   "تنظيف الجير بكام؟ السعر وإيه اللي بيحدده</h1>"
  ]
 ],
 "teeth-whitening.html": [
  [
   "<title>تبييض الأسنان بالليزر في 6 أكتوبر | د. أحمد ناصر – إنهانسد</title>",
   "<title>تبييض الأسنان بالليزر | د. أحمد ناصر – إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"تبييض الأسنان بالليزر في 6 أكتوبر | د. أحمد ناصر – إنهانسد\"",
   "property=\"og:title\" content=\"تبييض الأسنان بالليزر | د. أحمد ناصر – إنهانسد\""
  ],
  [
   "تبييض الأسنان في 6 أكتوبر</h1>",
   "تبييض الأسنان</h1>"
  ]
 ],
 "treatments.html": [
  [
   "<title>علاج الأسنان في 6 أكتوبر | أخصائي لكل علاج – إنهانسد</title>",
   "<title>علاج الأسنان | أخصائي لكل علاج – إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"علاج الأسنان في 6 أكتوبر | أخصائي لكل علاج – إنهانسد\"",
   "property=\"og:title\" content=\"علاج الأسنان | أخصائي لكل علاج – إنهانسد\""
  ]
 ],
 "veneers-cost.html": [
  [
   "<title>سعر الفينير في 6 أكتوبر 2026: من 2,500 جنيه للسنة | إنهانسد</title>",
   "<title>سعر الفينير 2026: من 2,500 جنيه للسنة | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"سعر الفينير في 6 أكتوبر 2026: من 2,500 جنيه للسنة | إنهانسد\"",
   "property=\"og:title\" content=\"سعر الفينير 2026: من 2,500 جنيه للسنة | إنهانسد\""
  ]
 ],
 "veneers.html": [
  [
   "<title>فينير الأسنان في 6 أكتوبر من 2,500 جنيه | إيماكس وكومبوزيت</title>",
   "<title>فينير الأسنان من 2,500 جنيه | إيماكس وكومبوزيت</title>"
  ],
  [
   "property=\"og:title\" content=\"فينير الأسنان في 6 أكتوبر من 2,500 جنيه | إيماكس وكومبوزيت\"",
   "property=\"og:title\" content=\"فينير الأسنان من 2,500 جنيه | إيماكس وكومبوزيت\""
  ],
  [
   "فينير الأسنان وتصميم الابتسامة في 6 أكتوبر</h1>",
   "فينير الأسنان وتصميم الابتسامة</h1>"
  ]
 ],
 "whitening-cost.html": [
  [
   "<title>سعر تبييض الأسنان في 6 أكتوبر 2026: من 3,000 جنيه | إنهانسد</title>",
   "<title>سعر تبييض الأسنان 2026: من 3,000 جنيه | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"سعر تبييض الأسنان في 6 أكتوبر 2026: من 3,000 جنيه | إنهانسد\"",
   "property=\"og:title\" content=\"سعر تبييض الأسنان 2026: من 3,000 جنيه | إنهانسد\""
  ],
  [
   "\"headline\": \"سعر تبييض الأسنان في 6 أكتوبر: من 3,000 جنيه\"",
   "\"headline\": \"سعر تبييض الأسنان 2026: من 3,000 جنيه | إنهانسد\""
  ],
  [
   "سعر تبييض الأسنان في 6 أكتوبر</h1>",
   "سعر تبييض الأسنان</h1>"
  ]
 ],
 "wisdom-tooth-removal.html": [
  [
   "<title>خلع ضرس العقل في 6 أكتوبر قرب الشيخ زايد | إنهانسد</title>",
   "<title>خلع ضرس العقل | إنهانسد</title>"
  ],
  [
   "property=\"og:title\" content=\"خلع ضرس العقل في 6 أكتوبر قرب الشيخ زايد | إنهانسد\"",
   "property=\"og:title\" content=\"خلع ضرس العقل | إنهانسد\""
  ],
  [
   "\"headline\": \"خلع ضرس العقل في 6 أكتوبر\"",
   "\"headline\": \"خلع ضرس العقل | إنهانسد\""
  ],
  [
   "خلع ضرس العقل في 6 أكتوبر</h1>",
   "خلع ضرس العقل</h1>"
  ]
 ],
 "dentist-near-al-hosary-6th-of-october.html": [
  [
   "\"جاي من الحصري أو المحور المركزي أو الحي الثامن؟ عيادة إنهانسد على بعد حوالي 3 كم بالعربية في ويست جيت. الطريق والركن والمواعيد.\"",
   "\"جاي من الحصري أو المحور المركزي أو الحي الثامن؟ عيادة إنهانسد على بعد حوالي 3 كم بالعربية في ويست جيت، 6 أكتوبر. الطريق والركن والمواعيد.\""
  ]
 ],
 "dentist-near-mall-of-arabia-6th-of-october.html": [
  [
   "\"جاي من مول العرب أو الحي السابع أو الكمبوندات اللي حواليه؟ عيادة إنهانسد على بعد حوالي 5 كم بالعربية على محور 26 يوليو. الطريق والركن والمواعيد.\"",
   "\"جاي من مول العرب أو الحي السابع أو الكمبوندات اللي حواليه؟ عيادة إنهانسد على بعد حوالي 5 كم بالعربية على محور 26 يوليو في 6 أكتوبر. الطريق والركن والمواعيد.\""
  ]
 ]
}
for rel,reps in TABLE.items():
    p=os.path.join(ROOT,rel); s=open(p,encoding="utf-8").read(); before=s
    for old,new in reps:
        if old in s: s=s.replace(old,new)
        elif new not in s: sys.exit("elite-titles: %s: not found: %s"%(rel,old[:90]))
    if s!=before: open(p,"w",encoding="utf-8").write(s); print("elite-titles:",rel)
