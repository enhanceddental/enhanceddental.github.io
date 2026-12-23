"""23 Dec 2026: say that booking needs no deposit, on the booking and implant pages (AR + EN).
Policy given by the clinic owner. Idempotent; stops the build on a missing anchor."""
import sys, pathlib

root = pathlib.Path(sys.argv[1])
done = 0


def add(name, line, start, before):
    """Insert line just before the first `before` that follows `start`."""
    global done
    p = root / name
    s = p.read_text(encoding="utf-8")
    if line in s: return
    i = s.find(start)
    j = s.find(before, i) if i >= 0 else -1
    if j < 0: raise SystemExit("no-deposit line: anchor missing in " + name)
    p.write_text(s[:j] + line + s[j:], encoding="utf-8"); done += 1


add("book.html", " الحجز من غير عربون.", '<p class="lead">', "</p>")
add("en/book.html", " No deposit to book.", '<p class="lead">', "</p>")
add("dental-implants.html", "<li>الحجز من غير عربون.</li>", "<!--local-section-->", "</ul>")
add("en/dental-implants.html", "<li>No deposit to book.</li>", "<!--local-section-->", "</ul>")
print("no-deposit line:", done, "pages changed")
