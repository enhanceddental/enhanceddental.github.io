"""30 Dec 2026, owner's word: don't mention Straumann's country. Removes the country label next to
Straumann on every page, the price calculator, structured data and llms.txt, in all languages.
Other systems keep their labels. Runs last (long name). Stops the build if a label is left."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
S = "Straumann"
R = [
 # Arabic, two systems joined
 ("وROOTT وStraumann السويسريتين", "وROOTT السويسرية وStraumann"),
 ("وروت ROOTT وستراومان Straumann السويسريتين", "وروت ROOTT السويسرية وستراومان Straumann"),
 # Arabic, adjective before
 ("بالزرعة السويسرية Straumann", "بزرعة Straumann"),
 ("الزرعة السويسرية Straumann", "زرعة Straumann"),
 ("الزرعة السويسرية (Straumann ستراومان)", "زرعة Straumann (ستراومان)"),
 ("الزرعة السويسرية (Straumann)", "زرعة Straumann"),
 ("زرعة سويسرية (Straumann ستراومان)", "زرعة Straumann (ستراومان)"),
 ("والسويسرية Straumann", "وStraumann"),
 ("بالسويسري Straumann", "بزرعة Straumann"),
 ("(سويسري، Straumann)", "(Straumann)"),
 ("(سويسري Straumann)", "(Straumann)"),
 ("سويسري Straumann", "Straumann"),
 # Arabic, adjective after
 ("Straumann (ستراومان) السويسرية", "Straumann (ستراومان)"),
 ("Straumann (ستراومان) السويسري", "Straumann (ستراومان)"),
 ("(Straumann سويسري)", "(Straumann)"),
 ("Straumann (سويسري)", "Straumann"),
 ("Straumann السويسرية", "Straumann"),
 ("Straumann السويسري", "Straumann"),
 ("زرعة ستراومان السويسرية", "زرعة ستراومان"),
 ("شركة ستراومان السويسرية", "شركة ستراومان"),
 ("ستراومان السويسرية", "ستراومان"),
 ("<td>سويسرية (Straumann)</td>", "<td>Straumann</td>"),
 ("<td>Straumann</td><td>سويسرا</td>", "<td>Straumann</td><td>—</td>"),
 # English
 ("ROOTT and Straumann (Swiss)", "ROOTT (Swiss) and Straumann"),
 ("ROOTT or Straumann (Swiss)", "ROOTT (Swiss) or Straumann"),
 ("and Straumann, from Switzerland, at", "and Straumann at"),
 ("the Swiss company Straumann", "the company Straumann"),
 ("Swiss implant (Straumann)", "Straumann implant"),
 ("Swiss (Straumann)", "Straumann"),
 ("(Swiss, Straumann)", "(Straumann)"),
 ("Straumann (Swiss)", "Straumann"),
 ("a Swiss Straumann", "a Straumann"),
 ("the Swiss Straumann", "Straumann"),
 ("Swiss Straumann", "Straumann"),
 ("<td>Straumann</td><td>Switzerland</td>", "<td>Straumann</td><td>—</td>"),
 # other languages
 ("Straumann (Schweiz)", "Straumann"), ("Straumann (Suiza)", "Straumann"),
 ("Straumann (Швейцария)", "Straumann"), ("瑞士 Straumann", "Straumann"),
]
NEAR = re.compile(r"(?:(?:Swiss|سويسري[ةه]?|السويسري[ةه]?|سويسرا|German|ألماني[ةه]?)[\s,،()]{0,3}(?:Straumann|ستراومان)|(?:Straumann|ستراومان)[\s(]{1,3}(?:\(ستراومان\)\s)?(?:Swiss|Switzerland|German|سويسري|السويسري|سويسرا|ألماني|Schweiz|Suiza|Швейц))|瑞士\s*Straumann")
changed = 0; left = []
for p in root.rglob("*"):
    if p.suffix not in (".html", ".txt", ".js", ".json", ".xml"): continue
    try: s = old = p.read_text(encoding="utf-8")
    except Exception: continue
    if S not in s and "ستراومان" not in s: continue
    for a, b in R: s = s.replace(a, b)
    t = re.sub(r"<[^>]+>", " ", s)
    for m in NEAR.finditer(t): left.append(f"{p.relative_to(root)}: {t[max(0,m.start()-20):m.end()+20]!r}")
    if s != old: p.write_text(s, encoding="utf-8"); changed += 1
print(f"Straumann without country: {changed} files")
if left: sys.exit("Straumann country label left:\n" + "\n".join(left[:40]))
