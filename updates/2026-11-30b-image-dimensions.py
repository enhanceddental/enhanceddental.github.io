# Idempotent patch (30 Nov 2026): add width/height to <img> tags that lack them, to stop layout shift (CLS)
import pathlib, re, struct, sys
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
def size(p):
    b = p.read_bytes()
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", b[16:24])
    if b[:2] == b"\xff\xd8":
        i = 2
        while i < len(b) - 9:
            if b[i] != 0xFF: i += 1; continue
            m = b[i + 1]
            if m in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", b[i + 5:i + 9]); return w, h
            i += 2 + struct.unpack(">H", b[i + 2:i + 4])[0]
    return None
cache = {}
n = 0
for f in root.rglob("*.html"):
    s = f.read_text(encoding="utf-8")
    def fix(m):
        global n
        tag = m.group(0)
        if re.search(r"\swidth=", tag): return tag
        src = re.search(r'src="([^"]+)"', tag)
        if not src or src.group(1).startswith(("http", "data:")): return tag
        img = (f.parent / src.group(1)).resolve()
        if img not in cache: cache[img] = size(img) if img.exists() else None
        wh = cache[img]
        if not wh: return tag
        n += 1
        return tag[:-1].rstrip("/").rstrip() + ' width="%d" height="%d">' % wh
    s2 = re.sub(r"<img\b[^>]*>", fix, s)
    if s2 != s: f.write_text(s2, encoding="utf-8")
print("image dimensions added:", n)
