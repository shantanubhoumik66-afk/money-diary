# Builds Budget Book (diary/index.html) from Money Diary's index.html: new name, green icon, "I have paid" yearly activation.
# Money Diary itself (index.html) is not changed by this.   Run:  python3 make_diary.py
import re
BB_VERSION = 'bb-2026.12.08.2'
s = open('index.html', encoding='utf-8').read()
paid = open('diary/paid.js', encoding='utf-8').read()
rep = [
    ('<title>Money Diary</title>', '<title>Budget Book</title>'),
    ('apple-mobile-web-app-title" content="Money Diary"', 'apple-mobile-web-app-title" content="Budget Book"'),
    ('href="manifest.webmanifest"', 'href="bb.webmanifest"'),
    ('href="icons/favicon-32.png"', 'href="icons/bb-favicon-32.png"'),
    ('href="icons/apple-touch-icon.png"', 'href="icons/bb-apple-touch-icon.png"'),
    ('<img src="icons/icon-192.png"', '<img src="icons/bb-icon-192.png"'),
    ('<meta name="theme-color" content="#0b0a14">', '<meta name="theme-color" content="#064e3b">'),
]
def cut(s, start, end, new):
    i = s.index(start); j = s.index(end, i)
    return s[:i] + new + s[j:]
# simple "I have paid" activation instead of codes
s = cut(s, 'async function licCheck(){', 'async function licActivate(', paid.split('const bbYear')[0])
s = cut(s, 'function viewPay(){', 'async function licFromHash(){', 'const bbYear' + paid.split('const bbYear')[1])
for a, b in rep:
    assert s.count(a) >= 1, a[:60]
    s = s.replace(a, b, 1)
s = re.sub(r'<meta name="app-version" content="[^"]+">', '<meta name="app-version" content="%s">' % BB_VERSION, s, count=1)
open('diary/index.html', 'w', encoding='utf-8').write(s)
print('diary/index.html built', BB_VERSION)
