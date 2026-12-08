# Builds the shareable "Budget Book" copy (diary/index.html) from Money Diary's index.html.
# Run after every change to index.html:  python3 make_diary.py
s = open('index.html', encoding='utf-8').read()
rep = [
    ('<title>Money Diary</title>', '<title>Budget Book</title>'),
    ('apple-mobile-web-app-title" content="Money Diary"', 'apple-mobile-web-app-title" content="Budget Book"'),
    ('href="manifest.webmanifest"', 'href="bb.webmanifest"'),
    ('href="icons/favicon-32.png"', 'href="icons/bb-favicon-32.png"'),
    ('href="icons/apple-touch-icon.png"', 'href="icons/bb-apple-touch-icon.png"'),
    ('<img src="icons/icon-192.png"', '<img src="icons/bb-icon-192.png"'),
    ('<meta name="theme-color" content="#0b0a14">', '<meta name="theme-color" content="#064e3b">'),
]
for a, b in rep:
    assert a in s, a
    s = s.replace(a, b, 1)
open('diary/index.html', 'w', encoding='utf-8').write(s)
print('diary/index.html built')
