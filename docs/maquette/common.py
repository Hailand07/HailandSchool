import re,json
I={'home':'<path d="M3 11l9-7 9 7v9h-6v-6H9v6H3z"/>','cash':'<rect x="2" y="6" width="20" height="12"/><circle cx="12" cy="12" r="3"/><path d="M6 10v4M18 10v4"/>',
'kids':'<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-7 7-7s7 3 7 7M16 4.500a4 4 0 010 7M18 14.500c2.500 1 4 3.500 4 6.500"/>','note':'<path d="M5 3h10l4 4v14H5z"/><path d="M9 12h6M9 16h6M9 8h2"/>',
'late':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>','msg':'<path d="M4 4h16v12H10l-6 5z"/>','school':'<path d="M3 21V9l9-5 9 5v12zM10 21v-6h4v6M7 12h2M15 12h2"/>',
'back':'<path d="M15 5l-7 7 7 7"/>','go':'<path d="M9 5l7 7-7 7"/>','ok':'<path d="M4 13l5 5L20 6"/>','warn':'<path d="M12 3l10 18H2zM12 10v5M12 18v.100"/>','user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-7 8-7s8 3 8 7"/>',
'add':'<path d="M12 5v14M5 12h14"/>','lock':'<rect x="5" y="11" width="14" height="10"/><path d="M8 11V7a4 4 0 018 0v4"/>','out':'<path d="M10 4H4v16h6M9 12h12M17 8l4 4-4 4"/>','key':'<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/>',
'phone':'<rect x="7" y="2" width="10" height="20"/><path d="M11 18h2"/>','pen':'<path d="M4 20l1-5L16 4l4 4L9 19z"/>','file':'<path d="M4 4h16v16H4zM4 9h16M10 9v11"/>','print':'<path d="M7 9V3h10v6M7 17H3V9h18v8h-4M7 14h10v7H7z"/>','sync':'<path d="M4 12a8 8 0 0114-5l2 2M20 12a8 8 0 01-14 5l-2-2M20 4v5h-5M4 20v-5h5"/>'}
ic=lambda n,s=26:f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'.replace('/>','></path>' if 0 else '/>')
def fix(h): # balises SVG : fermer explicitement
    return re.sub(r'<(path|circle|rect)([^>]*?)/>',r'<\1\2></\1>',h).replace('~','&nbsp;')
SOON='M1ASuivre.dc.html'; ECO='M2Ecole.dc.html'; ACC='M1Compte.dc.html'; SY='M1Synchro.dc.html'
NIL='class Component extends DCLogic { renderVals() { return {}; } }'
def page(name,title,body,js=NIL,w=390,h=844):
    body=fix(body)
    for t in ('div','span','a','button','label','p'): assert len(re.findall(f'<{t}[ >]',body))==body.count(f'</{t}>'),(name,t)
    open(f'project/{name}.dc.html','w').write(f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="./hs.css">
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#121316}}a:hover{{opacity:.85}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
{js}
</script>
</body>
</html>
''')
def hd(t,sub='',back=None,right='',me=None):
    m=f'<a class="m" href="{back}" aria-label="Retour">{ic("back",28)}</a>' if back else (f'<button class="m" onClick="{{{{goMe}}}}" aria-label="Mon compte">{ic("user",28)}</button>' if me else f'<span class="m"></span>')
    return f'<div class="hd">{m}<div class="n">{t}{f"<small>{sub}</small>" if sub else ""}</div>{right}</div>'
ON='<button class="pill {{pillCls}}" onClick="{{goSync}}"><i></i>{{pill}}</button>'
OFF=ON
def r(t,v='',sub='',icon='',href='',cls='',vc=''):
    tag='a' if href else 'div'; hr=f' href="{href}"' if href else ''
    if t.startswith('<span class="h') and not href and not sub: cls+=' tt'
    return f'<{tag} class="r {cls}"{hr}>{f'<span class="m ic">{ic(icon,24)}</span>' if icon else ""}<span class="t">{t}{f"<small>{sub}</small>" if sub else ""}</span>{f"""<span class="v {vc}">{v}</span>""" if v else ""}{ic("go",20) if href else ""}</{tag}>'
def nav(items,on=0): return '<div class="nav">'+''.join(f'<a {"class=on " if 0 else ""}{"class=\"on\" " if i==on else ""}href="{h}">{ic(k)}{t}</a>' for i,(t,k,h) in enumerate(items))+'</div>'
S=lambda b:f'<div class="s">{b}</div>'
LOGO=lambda s,d=0:f'<svg width="{s}" height="{s}" viewBox="0 0 64 64" role="img" aria-label="Logo Hailand School"><rect width="64" height="64" rx="16" fill="{"#FFFFFF" if d else "#121316"}"/><path d="M19 14v36M45 14v36" stroke="{"#121316" if d else "#FFFFFF"}" stroke-width="10"/><path d="M24 32h16" stroke="#FFD21F" stroke-width="10"/></svg>'
KEYS='<div class="keys"><sc-for list="{{keys}}" as="k" hint-placeholder-count="12"><button aria-label="{{k.label}}" onClick="{{k.press}}">{{k.t}}</button></sc-for></div>'
DOTS='<div class="dots" role="img" aria-label="{{said}}"><i class="{{d1}}"></i><i class="{{d2}}"></i><i class="{{d3}}"></i><i class="{{d4}}"></i></div>'
DOTJS="""dots(p) { const o = { said: p.length + ' chiffres sur 4' }; [1,2,3,4].forEach((i) => { o['d' + i] = p.length >= i ? 'on' : ''; }); return o; }
keys(press) { return ['1','2','3','4','5','6','7','8','9','','0','⌫'].map((t) => ({ t, label: t === '⌫' ? 'Effacer' : t || 'Touche vide', press: () => t && press(t) })); }"""

FNAV=lambda on=3: nav([('Accueil','home','M1Fondateur.dc.html'),('Argent','cash','M4ImpayesFondateur.dc.html'),('Élèves','kids','M3Eleves.dc.html'),('École','school',ECO)],on)
F="const f = (n) => String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g, '\\u00a0');"
SEG=lambda v,l:f'<div class="seg" role="group" aria-label="{l}"><sc-for list="{{{{{v}}}}}" as="x" hint-placeholder-count="3"><button aria-pressed="{{{{x.on}}}}" onClick="{{{{x.pick}}}}">{{{{x.t}}}}</button></sc-for></div>'
IF=lambda c,b,p='false':f'<sc-if value="{{{{{c}}}}}" hint-placeholder-val="{{{{ {p} }}}}">{b}</sc-if>'
BK=lambda fn,t,sub='':f'<div class="hd"><button class="m" onClick="{{{{{fn}}}}}" aria-label="Retour">{ic("back",28)}</button><div class="n">{t}{f"<small>{sub}</small>" if sub else ""}</div></div>'
W=lambda b:f'<div style="width: 390px; height: 844px">{b}</div>'
IC=lambda n:f'<span class="m ic">{ic(n,24)}</span>'
SEGJS="seg(list, cur, key) { return list.map((t) => ({ t, on: t === cur ? 'true' : 'false', pick: () => this.setState({ [key]: t, msg: '' }) })); }"
C=lambda init,meth,rv:f"class Component extends DCLogic {{\nconstructor(p) {{ super(p); this.state = {init}; }}\n{SEGJS}\n{meth}\nrenderVals() {{\n{F}\nconst s = this.state, set = (o) => () => this.setState(o);\n{rv}\n}}\n}}"
