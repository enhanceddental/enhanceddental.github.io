"""llms.txt 'Patients from abroad': the UK patients link was inserted inside the Gulf FAQ link's
parentheses on 23 Dec, which broke both links. Put each page on its own line, add the international
implants page, and say where prices in pounds, euros and dollars are. Idempotent."""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
S = "https://enhanceddentalclinic.com/en/"
p = root / "llms.txt"
s = p.read_text(encoding="utf-8")
MARK = f"- [Dental treatment in Egypt for UK patients]({S}dental-treatment-egypt-uk-patients.html)"
if MARK in s:
    print("llms abroad links: already"); sys.exit()
bad = f"({S}dental-treatment-egypt-gulf-faq.html Patients travelling from the UK: {S}dental-treatment-egypt-uk-patients.html)"
if s.count(bad) != 1:
    raise SystemExit(f"llms abroad links: broken link not found once ({s.count(bad)})")
s = s.replace(bad, f"({S}dental-treatment-egypt-gulf-faq.html)")
gulf_line_end = "trips, visits and prices for implants and veneers.\n"
i = s.index(f"({S}dental-treatment-egypt-gulf-faq.html)")
j = s.index(gulf_line_end, i) + len(gulf_line_end)
add = (MARK + ": nearest airport (Sphinx International, about 16 km), UK visa facts, visits per treatment, prices in pounds.\n"
       f"- [Dental implants in Egypt for international patients]({S}dental-implants-egypt-international-patients.html): two trips, healing time, published prices, who places the implants.\n"
       f"- Prices in pounds, euros and dollars: {S}dental-prices.html#other-currencies (also on the veneer and implant price pages, in the 'Coming from abroad' sections).\n")
s = s[:j] + add + s[j:]
p.write_text(s, encoding="utf-8")
print("llms abroad links: done")
