#!/usr/bin/env python3
"""IndexNow key file (Bing, Yandex, Seznam, Naver): lets us ping new/changed URLs."""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else "public"
KEY = "4d7af968c0ef6c33f16ee66d5e6d303d"
open(os.path.join(root, KEY + ".txt"), "w", encoding="utf-8").write(KEY)
print("indexnow key written")
