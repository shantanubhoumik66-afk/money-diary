# Builds Budget Book (diary/index.html) from Money Diary's index.html: new name, green icon, "I have paid" yearly activation.
# Money Diary itself (index.html) is not changed by this.   Run:  python3 make_diary.py
import re
BB_VERSION = 'bb-2026.12.11.5'
s = open('index.html', encoding='utf-8').read()
paid = open('diary/paid.js', encoding='utf-8').read()
one = open('diary/onecredit.js', encoding='utf-8').read()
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
# one credit amount: "Morning" is shown as "Credit", Evening is hidden
for a, b in [("'Morning'", "'Credit'"), ('>Morning<', '>Credit<'), ("'Morning avg'", "'Credit avg'"), ('☀ Morning ₹', 'Credit ₹'), ("l==='Morning'?'tm'", "l==='Credit'?'tm'"), ('>Total Credit<', '>Credit<')]:
    s = s.replace(a, b)

s = s.replace('</body>', '<script>' + one + '</script>\n</body>', 1)
for a, b in [
    ("`morning ${inr(ws.reduce((s2,r)=>s2+r.m,0))} · evening ${inr(ws.reduce((s2,r)=>s2+r.e,0))}`", "''"),
    ("if(met==='credit')lines.push(`Morning ${inr(r.m)} · Evening ${inr(r.e)}${r.u?` · Total-only ${inr(r.u)}`:''} · ", "if(met==='credit')lines.push(`"),
    ('without a morning/evening split. Leave Morning and Evening empty to keep it, or type them to replace it.', 'from an import. Leave Credit empty to keep it, or type a new amount to replace it.'),
    ('mark the day as off if Morning and Evening are empty', 'mark the day as off if no credit is entered'),
    ('add morning, evening, an expense, or tick Off day.', 'add credit, an expense, or tick Off day.'),
    ('Write your daily credit (morning and evening) and expenses.', 'Write your daily credit and expenses.'),
    ('const bizOf=ym=>!SHARE&&dkOf(ym)?dkOf(ym).nett:bizBase(ym);', 'const bizOf=ym=>0;'),
    ("lineSm('Total credit + business'", "lineSm('Total credit'"),
    ('<p class="note" style="margin:8px 0 0">Business amount is not included here; it is in the Overview.</p>', ''),
    ('Credit ${inr(r.credit)} + Business ${inr(Math.round(r.biz))} − Expenses', 'Credit ${inr(r.credit)} − Expenses'),
    ("lines.push('Business and MF are monthly, so they are spread evenly over the days.')", "lines.push('MF is monthly, so it is spread evenly over the days.')"),
    ('I can answer questions about your credit, business, expenses,', 'I can answer questions about your credit, expenses,'),
    ('Monthly business amount and MF', 'Monthly MF'),
    # one MF amount instead of Angel One / Groww
    ("const fundNames=[...new Set([...Object.values(DB.mfF).flatMap(o=>Object.keys(o)),...Object.values(DB.manualM).flatMap(o=>Object.keys(o.mf||{}))])];\n  if(!fundNames.length)fundNames.push('Angel One MF','Groww MF');\n  const F=mfFOf(st.em);",
     "const fundNames=['MF'];\n  const F={MF:Object.values(mfFOf(st.em)).reduce((a,b)=>a+(+b||0),0)};"),
    ("const mfFOf=ym=>(DB.manualM[ym]&&DB.manualM[ym].mf)||DB.mfF[ym]||(DB.mf[ym]?{MF:DB.mf[ym]}:{});",
     "const mfFOf=ym=>{const o=(DB.manualM[ym]&&DB.manualM[ym].mf)||DB.mfF[ym]||(DB.mf[ym]?{MF:DB.mf[ym]}:{});const t=Object.values(o).reduce((a,b)=>a+(+b||0),0);return t?{MF:t}:{}};"),
    ("mfF[ym]={'Angel One MF':40000,'Groww MF':15000};", "mfF[ym]={'MF':55000};"),
    ("funds:[{name:'ANGEL ONE',inv:440000,roi:.12,val:492800},{name:'GROWW',inv:165000,roi:.14,val:188100}]", "funds:[{name:'MF',inv:605000,roi:.125,val:680900}]"),
    ('(like “Angel oneMF” and “Groww MF”)', '(like “MF”)'),
    ('const H=DB.funds||[];', "const H=(DB.funds&&DB.funds.length)?[DB.funds.reduce((a,f)=>({name:'MF',inv:a.inv+(+f.inv||0),val:a.val+(+f.val||0),roi:0}),{name:'MF',inv:0,val:0,roi:0})].map(f=>({...f,roi:f.inv?(f.val-f.inv)/f.inv:0})):[];"),
]:
    assert a in s, a[:50]
    s = s.replace(a, b, 1)
s = s.replace('</style>', 'html.share,html.share[data-look]{--e:var(--m)!important}\n</style>', 1)
s = re.sub(r'<meta name="app-version" content="[^"]+">', '<meta name="app-version" content="%s">' % BB_VERSION, s, count=1)
open('diary/index.html', 'w', encoding='utf-8').write(s)
print('diary/index.html built', BB_VERSION)
