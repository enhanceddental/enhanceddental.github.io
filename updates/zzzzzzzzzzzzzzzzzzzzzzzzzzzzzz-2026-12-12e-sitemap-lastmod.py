#!/usr/bin/env python3
"""Set sitemap lastmod to 2026-12-12 for pages edited on 12 Dec 2026 (headings, doctor lines, guide, home)."""
import sys, os, re
pub = sys.argv[1]
DATE = '2026-12-12'
SLUGS = ['teeth-whitening', 'root-canal-treatment', 'cosmetic-fillings', 'dental-crowns', 'veneers', 'dental-implants',
 'orthodontics', 'clear-aligners', 'scaling-and-polishing', 'gum-treatment', 'hollywood-smile', 'extractions-wisdom-teeth',
 'wisdom-tooth-removal', 'dentures', 'general-dentistry', 'cosmetic-dentistry', 'endodontist-6th-of-october',
 'emergency-dental-care', 'tooth-nerve-inflammation', 'dental-implant-cost', 'after-wisdom-tooth-removal',
 'veneers-vs-lumineers', 'fixed-vs-removable-hollywood-smile', 'sensitivity-after-teeth-whitening',
 'does-scaling-damage-enamel', 'tooth-sensitivity', 'clear-aligners-vs-braces', 'how-to-choose-a-dentist-6th-of-october',
 'root-canal-cost', 'whitening-cost']
B = 'https://enhanceddentalclinic.com/'
locs = {B, B + 'en/'} | {B + s + '.html' for s in SLUGS} | {B + 'en/' + s + '.html' for s in SLUGS}
p = os.path.join(pub, 'sitemap.xml')
sm = open(p, encoding='utf-8').read()
n = 0
def fix(m):
    global n
    blk = m.group(0)
    loc = re.search(r'<loc>(.*?)</loc>', blk).group(1)
    if loc not in locs: return blk
    lm = re.search(r'<lastmod>(.*?)</lastmod>', blk)
    if lm and lm.group(1) >= DATE: return blk
    n += 1
    if lm: return blk.replace(lm.group(0), '<lastmod>%s</lastmod>' % DATE, 1)
    return blk.replace('</loc>', '</loc><lastmod>%s</lastmod>' % DATE, 1)
sm2 = re.sub(r'<url>.*?</url>', fix, sm, flags=re.S)
if sm2 != sm: open(p, 'w', encoding='utf-8').write(sm2)
print('sitemap-lastmod: %d entries set to %s' % (n, DATE))
