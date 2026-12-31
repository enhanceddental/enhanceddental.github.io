#!/usr/bin/env python3
"""Implant and root canal price pages, Zayed root canal pages and the English
root canal page get one real Google review each (Dec 2026, quoted as written),
placed just before the questions section, like the treatment pages already do."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
BQ = ('<blockquote style="margin:0 0 22px;padding:0;padding-inline-start:18px;'
      'border-inline-start:2px solid var(--gold)"><p>“{q}”</p>'
      '<p class="muted" style="margin:6px 0 0;font-size:.85rem">{src}</p></blockquote>')
AR_RC = ("عملت عندهم حشو عصب وترميم للسن، وكل حاجة كانت أحسن مما توقعت. الدكاترة في منتهى "
         "الشطارة والاحترافية والاهتمام، وكانوا حريصين إني أكون مرتاحة ومطمنة طول الوقت.")
EN_RC = ("I had a root canal and a filling done, and everything was even better than I expected. "
         "The doctors were incredibly skilled, professional, and attentive, and they made sure "
         "I felt comfortable and at ease the whole time.")
AR_IMP = ("يحرصان على شرح كل خطوة للمريض قبل البدء، مما يمنحه الثقة والطمأنينة. … "
          "العيادة نظيفة والاهتمام بالمريض مستمر.")
EN_IMP = ("The implant they used was pricier than the one I asked for, and Dr. Ahmed and "
          "Dr. Mahmoud wouldn't take a single extra pound. … Spotless clinic, kindest team, "
          "that I highly recommend.")
AR_SRC = "تقييم على جوجل · ديسمبر 2026"
EN_SRC = "Google review · December 2026"
EN_SRC_TR = "Google review, written in Arabic, translation by Google · December 2026"
JOBS = [
    ("dental-implant-cost.html", "<h2>أسئلة شائعة</h2>", "مريض زرع عندنا كتب إيه؟", AR_IMP, AR_SRC),
    ("en/dental-implant-cost.html", "<h2>Frequently asked questions</h2>", "What an implant patient wrote", EN_IMP, EN_SRC),
    ("root-canal-cost.html", "<h2>أسئلة شائعة</h2>", "مريض عمل حشو عصب عندنا كتب إيه؟", AR_RC, AR_SRC),
    ("en/root-canal-cost.html", "<h2>Common questions</h2>", "What a root canal patient wrote", EN_RC, EN_SRC_TR),
    ("root-canal-sheikh-zayed.html", "<h2>أسئلة شائعة</h2>", "مريض عمل حشو عصب عندنا كتب إيه؟", AR_RC, AR_SRC),
    ("en/root-canal-sheikh-zayed.html", "<h2>Common questions</h2>", "What a root canal patient wrote", EN_RC, EN_SRC_TR),
    ("en/root-canal-treatment.html", "<h2>Questions patients ask</h2>", "What a root canal patient wrote", EN_RC, EN_SRC_TR),
]
MARK = "<!--price-page-review-->"
done = []
for rel, anchor, h2, q, src in JOBS:
    p = root / rel
    t = p.read_text(encoding="utf-8")
    if MARK in t:
        continue
    if t.count(anchor) != 1:
        sys.exit(f"anchor not found once in {rel}")
    block = MARK + f"<h2>{h2}</h2>" + BQ.format(q=q, src=src)
    p.write_text(t.replace(anchor, block + anchor, 1), encoding="utf-8")
    done.append(rel)
print(f"patient review added: {len(done)} pages: {', '.join(done)}")
