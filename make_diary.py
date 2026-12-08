# Builds Budget Book (diary/index.html) from Money Diary's index.html and adds the owner tools.
# Money Diary itself (index.html) is not changed by this.   Run:  python3 make_diary.py
import re
BB_VERSION = 'bb-2026.12.08.1'
s = open('index.html', encoding='utf-8').read()
owner = open('diary/owner.js', encoding='utf-8').read()
rep = [
    ('<title>Money Diary</title>', '<title>Budget Book</title>'),
    ('apple-mobile-web-app-title" content="Money Diary"', 'apple-mobile-web-app-title" content="Budget Book"'),
    ('href="manifest.webmanifest"', 'href="bb.webmanifest"'),
    ('href="icons/favicon-32.png"', 'href="icons/bb-favicon-32.png"'),
    ('href="icons/apple-touch-icon.png"', 'href="icons/bb-apple-touch-icon.png"'),
    ('<img src="icons/icon-192.png"', '<img src="icons/bb-icon-192.png"'),
    ('<meta name="theme-color" content="#0b0a14">', '<meta name="theme-color" content="#064e3b">'),
    ('function viewOverview(){', owner + 'function viewOverview(){'),
    ("function render(){\n", "function render(){\n  if(SHARE&&location.hash==='#owner')return viewOwner();\n"),
    ("async function licCheck(){if(!SHARE)return LIC={ok:true};", "async function licCheck(){if(!SHARE)return LIC={ok:true};try{if(localStorage.getItem('bb.ownerkey'))return LIC={ok:true,owner:true,exp:'',left:9999}}catch(e){}"),
    ("""${ren?'<button class="btn" type="button" id="pyBack" style="margin-top:6px">← Back to my book</button>':''}</section>`;""",
     """${ren?'<button class="btn" type="button" id="pyBack" style="margin-top:6px">← Back to my book</button>':''}<p style="margin:18px 0 0;font-size:11px;opacity:.45"><a href="#owner" style="color:inherit">Owner</a></p></section>`;"""),
]
for a, b in rep:
    assert s.count(a) >= 1, a[:60]
    s = s.replace(a, b, 1)
s = re.sub(r'<meta name="app-version" content="[^"]+">', '<meta name="app-version" content="%s">' % BB_VERSION, s, count=1)
open('diary/index.html', 'w', encoding='utf-8').write(s)
print('diary/index.html built', BB_VERSION)
