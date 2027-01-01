import re,json
I={'home':'<path d="M3 11l9-7 9 7v9h-6v-6H9v6H3z"/>','cash':'<rect x="2" y="6" width="20" height="12"/><circle cx="12" cy="12" r="3"/><path d="M6 10v4M18 10v4"/>',
'kids':'<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-7 7-7s7 3 7 7M16 4.500a4 4 0 010 7M18 14.500c2.500 1 4 3.500 4 6.500"/>','note':'<path d="M5 3h10l4 4v14H5z"/><path d="M9 12h6M9 16h6M9 8h2"/>',
'late':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>','msg':'<path d="M4 4h16v12H10l-6 5z"/>','school':'<path d="M3 21V9l9-5 9 5v12zM10 21v-6h4v6M7 12h2M15 12h2"/>',
'back':'<path d="M15 5l-7 7 7 7"/>','go':'<path d="M9 5l7 7-7 7"/>','ok':'<path d="M4 13l5 5L20 6"/>','warn':'<path d="M12 3l10 18H2zM12 10v5M12 18v.100"/>','user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-7 8-7s8 3 8 7"/>',
'add':'<path d="M12 5v14M5 12h14"/>','lock':'<rect x="5" y="11" width="14" height="10"/><path d="M8 11V7a4 4 0 018 0v4"/>','out':'<path d="M10 4H4v16h6M9 12h12M17 8l4 4-4 4"/>','key':'<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/>',
'phone':'<rect x="7" y="2" width="10" height="20"/><path d="M11 18h2"/>','pen':'<path d="M4 20l1-5L16 4l4 4L9 19z"/>','file':'<path d="M4 4h16v16H4zM4 9h16M10 9v11"/>','print':'<path d="M7 9V3h10v6M7 17H3V9h18v8h-4M7 14h10v7H7z"/>','sync':'<path d="M4 12a8 8 0 0114-5l2 2M20 12a8 8 0 01-14 5l-2-2M20 4v5h-5M4 20v-5h5"/>'}
ic=lambda n,s=26:f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true">{I[n]}</svg>'.replace('/>','></path>' if 0 else '/>')
def fix(h): # balises SVG : fermer explicitement
    return re.sub(r'<(path|circle|rect)([^>]*?)/>',r'<\1\2></\1>',h).replace('~','&nbsp;')
SOON='M1ASuivre.dc.html'; ACC='M1Compte.dc.html'; SY='M1Synchro.dc.html'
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
a{{color:#17181C}}a:hover{{opacity:.85}}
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
    return f'<{tag} class="r {cls}"{hr}><span class="m">{ic(icon) if icon else ""}</span><span class="t">{t}{f"<small>{sub}</small>" if sub else ""}</span>{f"""<span class="v {vc}">{v}</span>""" if v else ""}{ic("go",20) if href else ""}</{tag}>'
def nav(items): return '<div class="nav">'+''.join(f'<a {"class=on " if 0 else ""}{"class=\"on\" " if i==0 else ""}href="{h}">{ic(k)}{t}</a>' for i,(t,k,h) in enumerate(items))+'</div>'
S=lambda b:f'<div class="s">{b}</div>'
LOGO=lambda s:f'<svg width="{s}" height="{s}" viewBox="0 0 64 64" role="img" aria-label="Logo Hailand School"><rect width="64" height="64" fill="#17181C"/><path d="M20 12v40M46 12v40" stroke="#FFFFFF" stroke-width="8"/><path d="M0 32h64" stroke="#FFFFFF" stroke-width="5"/><path d="M8 0v64" stroke="#E0666B" stroke-width="3"/></svg>'
KEYS='<div class="keys"><sc-for list="{{keys}}" as="k" hint-placeholder-count="12"><button aria-label="{{k.label}}" onClick="{{k.press}}">{{k.t}}</button></sc-for></div>'
DOTS='<div class="dots" role="img" aria-label="{{said}}"><i class="{{d1}}"></i><i class="{{d2}}"></i><i class="{{d3}}"></i><i class="{{d4}}"></i></div>'
DOTJS="""dots(p) { const o = { said: p.length + ' chiffres sur 4' }; [1,2,3,4].forEach((i) => { o['d' + i] = p.length >= i ? 'on' : ''; }); return o; }
keys(press) { return ['1','2','3','4','5','6','7','8','9','','0','⌫'].map((t) => ({ t, label: t === '⌫' ? 'Effacer' : t || 'Touche vide', press: () => t && press(t) })); }"""
# --- départ
roles=[('Fondateur','Elhadj Mamadou Bah','M1Fondateur','school'),('Comptable','Ibrahima Camara','M1Comptable','cash'),('Direction des études','Aïssatou Sow','M1Direction','note'),('Secrétariat','Kadiatou Barry','M1Secretariat','kids'),('Enseignant','Ousmane Sylla','M1Enseignant','pen'),('Surveillant','Moussa Camara','M1Surveillant','ok')]
page('M1Depart','Départ de la maquette',S(hd('Essayer le logiciel','Maquette, données d’exemple')+'<div class="pg">'+r('<span class="h">Première fois</span>')+r('Se connecter','','numéro et mot de passe','phone','M1Connexion.dc.html')+r('<span class="h">Tous les jours</span>')+r('Ouvrir avec son code','','sans réseau','lock','M1Ouvrir.dc.html')+r('<span class="h">Aller directement chez</span>')+''.join(r(a,'',b,i,c+'.dc.html') for a,b,c,i in roles)+'<div class="fill"></div></div>'))
# --- connexion
page('M1Connexion','Connexion',S(f'<div class="pg"><div class="in" style="padding-top: 44px; padding-bottom: 20px">{LOGO(72)}<div style="font-size: 34px; line-height: 42px; font-weight: 700; margin-top: 16px">Hailand School</div><p style="font-size: 18px; line-height: 26px; margin-top: 6px">La caisse et les notes de l’école, même sans réseau.</p></div>'
'<label class="f">Votre numéro de téléphone<input inputmode="tel" autocomplete="tel" placeholder="620 00 00 00" value="{{phone}}" onChange="{{setPhone}}"></label>'
'<label class="f" style="padding-top: 22px">Votre mot de passe<input type="{{type}}" autocomplete="current-password" value="{{pass}}" onChange="{{setPass}}"></label>'
'<div class="in"><button onClick="{{toggle}}" style="min-height: 48px; padding: 0; border: 0; background: transparent; text-decoration: underline">{{toggleText}}</button><sc-if value="{{err}}" hint-placeholder-val="{{ false }}"><p class="red" role="alert" style="font-weight: 600; margin-top: 8px">{{err}}</p></sc-if></div><div style="flex: 1"></div></div>'
'<div class="foot"><sc-if value="{{ok}}" hint-placeholder-val="{{ true }}"><a class="btn" href="M1Ecole.dc.html">Se connecter</a></sc-if><sc-if value="{{ko}}" hint-placeholder-val="{{ false }}"><button class="btn" onClick="{{tryIt}}">Se connecter</button></sc-if><div style="font-size: 15px; line-height: 21px; text-align: center">Pas de compte ? Le fondateur de l’école vous en crée un.</div></div>'),
"""class Component extends DCLogic {
constructor(p) { super(p); this.state = { phone: '620 00 00 01', pass: 'provisoire', see: false, tried: false }; }
renderVals() {
const s = this.state, d = s.phone.replace(/\\D/g, '').replace(/^(00)?224(?=\\d{9}$)/, ''), okP = /^[36]\\d{8}$/.test(d), ok = okP && s.pass.length > 0;
return { phone: s.phone, pass: s.pass, type: s.see ? 'text' : 'password', toggleText: s.see ? 'Cacher le mot de passe' : 'Voir le mot de passe', ok, ko: !ok,
err: s.tried && !ok ? (okP ? 'Tapez votre mot de passe.' : 'Le numéro doit avoir 9 chiffres, comme 620 00 00 00.') : '',
setPhone: (e) => this.setState({ phone: e.target.value, tried: false }), setPass: (e) => this.setState({ pass: e.target.value, tried: false }),
toggle: () => this.setState({ see: !s.see }), tryIt: () => this.setState({ tried: true }) };
}
}""")
page('M1Ecole','Choix de l’école',S(hd('Quelle école ?','Votre compte en a deux','M1Connexion.dc.html')+'<div class="pg">'+r('<span class="h">GS La Réussite</span>','','Ratoma. Vous êtes fondateur','school','M1MotDePasse.dc.html')+r('<span class="h">École Les Pionniers</span>','','Matoto. Vous êtes fondateur','school','M1MotDePasse.dc.html')+'<div class="in"><p>Ce téléphone travaillera pour une seule école. Pour en changer, il faudra se déconnecter.</p></div><div style="flex: 1"></div></div>'))
page('M1MotDePasse','Nouveau mot de passe',S(hd('Nouveau mot de passe','Le premier était provisoire','M1Ecole.dc.html')+'<div class="pg"><label class="f" style="padding-top: 24px">Choisissez un mot de passe<input type="{{type}}" autocomplete="new-password" value="{{a}}" onChange="{{setA}}"></label><label class="f" style="padding-top: 22px">Tapez-le encore<input type="{{type}}" autocomplete="new-password" value="{{b}}" onChange="{{setB}}"></label><div class="in"><button onClick="{{toggle}}" style="min-height: 48px; padding: 0; border: 0; background: transparent; text-decoration: underline">{{toggleText}}</button></div>'
'<div class="r" style="border-top: 1px solid #C9D8E8"><span class="m"><sc-if value="{{long}}" hint-placeholder-val="{{ false }}">'+ic('ok')+'</sc-if></span><span class="t">Au moins 8 caractères</span><span class="v">{{count}}</span></div><div class="r"><span class="m"><sc-if value="{{same}}" hint-placeholder-val="{{ false }}">'+ic('ok')+'</sc-if></span><span class="t">Les deux sont pareils</span></div><div class="fill"></div></div><div class="foot"><sc-if value="{{ok}}" hint-placeholder-val="{{ false }}"><a class="btn" href="M1CreerCode.dc.html">Enregistrer</a></sc-if><sc-if value="{{ko}}" hint-placeholder-val="{{ true }}"><button class="btn no" disabled>Enregistrer</button></sc-if></div>'),
"""class Component extends DCLogic {
constructor(p) { super(p); this.state = { a: '', b: '', see: false }; }
renderVals() {
const s = this.state, long = s.a.length >= 8, same = s.a.length > 0 && s.a === s.b;
return { a: s.a, b: s.b, long, same, ok: long && same, ko: !(long && same), count: s.a.length + ' sur 8', type: s.see ? 'text' : 'password', toggleText: s.see ? 'Cacher' : 'Voir ce que je tape',
setA: (e) => this.setState({ a: e.target.value }), setB: (e) => this.setState({ b: e.target.value }), toggle: () => this.setState({ see: !s.see }) };
}
}""")
page('M1CreerCode','Création du code',S(hd('{{title}}','Il ouvre l’appli sans réseau','M1MotDePasse.dc.html')+'<div class="pg"><div class="in" style="padding-top: 40px"><p style="font-size: 24px; line-height: 32px; font-weight: 600">{{ask}}</p><div style="margin: 36px 0 28px">'+DOTS+'</div><p class="red" role="alert" style="font-weight: 600; min-height: 48px">{{err}}</p></div><div style="flex: 1"></div></div><sc-if value="{{typing}}" hint-placeholder-val="{{ true }}">'+KEYS+'</sc-if><sc-if value="{{done}}" hint-placeholder-val="{{ false }}"><div class="foot"><a class="btn" href="M1Fondateur.dc.html">Commencer</a></div></sc-if>'),
"""class Component extends DCLogic {
constructor(p) { super(p); this.state = { first: '', p: '', err: '', done: false }; }
"""+DOTJS+"""
press(t) {
const s = this.state; if (t === '⌫') return this.setState({ p: s.p.slice(0, -1) });
const p = (s.p + t).slice(0, 4);
if (p.length < 4) return this.setState({ p, err: '' });
if (!s.first) return this.setState({ first: p, p: '', err: '' });
if (p === s.first) return this.setState({ p, done: true });
this.setState({ first: '', p: '', err: 'Les deux codes sont différents. Recommencez.' });
}
renderVals() {
const s = this.state;
return { ...this.dots(s.p), keys: this.keys((t) => this.press(t)), err: s.err, done: s.done, typing: !s.done, title: s.first ? 'Encore une fois' : 'Votre code',
ask: s.done ? 'C’est bon. Retenez bien ce code.' : s.first ? 'Tapez le même code.' : 'Choisissez 4 chiffres.' };
}
}""")
page('M1Ouvrir','Ouverture par code',S(hd('Ibrahima Camara','Comptable, GS La Réussite')+'<div class="pg"><div class="in" style="padding-top: 40px"><p style="font-size: 24px; line-height: 32px; font-weight: 600">{{ask}}</p><div style="margin: 36px 0 28px">'+DOTS+'</div><p class="red" role="alert" style="font-weight: 600; min-height: 48px">{{err}}</p><p style="font-size: 15px">Essai de la maquette : 2580</p></div><div style="flex: 1"></div><div class="in"><a href="M1Connexion.dc.html" style="display: inline-flex; min-height: 48px; align-items: center">J’ai oublié mon code</a></div></div><sc-if value="{{typing}}" hint-placeholder-val="{{ true }}">'+KEYS+'</sc-if><sc-if value="{{done}}" hint-placeholder-val="{{ false }}"><div class="foot"><a class="btn" href="M1Comptable.dc.html">Ouvrir ma caisse</a></div></sc-if><sc-if value="{{locked}}" hint-placeholder-val="{{ false }}"><div class="foot"><a class="btn" href="M1Connexion.dc.html">Taper mon mot de passe</a></div></sc-if>'),
"""class Component extends DCLogic {
constructor(p) { super(p); this.state = { p: '', left: 5, err: '', done: false }; }
"""+DOTJS+"""
press(t) {
const s = this.state; if (t === '⌫') return this.setState({ p: s.p.slice(0, -1) });
const p = (s.p + t).slice(0, 4);
if (p.length < 4) return this.setState({ p, err: '' });
if (p === '2580') return this.setState({ p, done: true, err: '' });
const left = s.left - 1;
this.setState({ p: '', left, err: left ? 'Code faux. Il reste ' + left + (left > 1 ? ' essais.' : ' essai.') : 'Trop de codes faux.' });
}
renderVals() {
const s = this.state, locked = s.left === 0;
return { ...this.dots(s.p), keys: this.keys((t) => this.press(t)), err: s.err, done: s.done, locked, typing: !s.done && !locked, ask: s.done ? 'Bonjour Ibrahima.' : locked ? 'Le code est bloqué.' : 'Tapez votre code.' };
}
}""")
# --- accueils
def shell(who,role,tel,dev,rows,refused,code):
    rj=json.dumps(rows,ensure_ascii=False).replace('~','\\u00a0')
    me=('<sc-if value="{{vMe}}" hint-placeholder-val="{{ false }}"><div class="s">'+f'<div class="hd"><button class="m" onClick="{{{{goHome}}}}" aria-label="Retour">{ic("back",28)}</button><div class="n">Mon compte</div></div><div class="pg"><div class="in" style="padding-top: 20px; border-bottom: 1px solid #C9D8E8"><p style="font-size: 26px; line-height: 34px; font-weight: 700">{who}</p><p>{role}, GS La Réussite</p><p>{tel}</p></div>'
    +r('Ce téléphone',dev[0],sub=dev[1],icon='phone')+r('Changer mon code',icon='lock',href='M1CreerCode.dc.html')+r('Changer mon mot de passe',icon='key',href='M1MotDePasse.dc.html')+f'<button class="r" onClick="{{{{goSync}}}}"><span class="m">{ic("sync")}</span><span class="t">Ce qui attend le réseau</span><span class="v">{{{{wait}}}}</span>{ic("go",20)}</button>'+r('Verrouiller maintenant',icon='lock',href=code)
    +'<sc-if value="{{askOut}}" hint-placeholder-val="{{ false }}"><div class="in hl" role="alert"><p>{{outMsg}}</p></div></sc-if><div class="fill"></div></div><div class="foot"><sc-if value="{{canOut}}" hint-placeholder-val="{{ false }}"><a class="btn" href="M1Connexion.dc.html">Oui, me déconnecter</a></sc-if><button class="btn o" onClick="{{out}}">{{outText}}</button></div></div></sc-if>')
    ref=f'<div class="r"><span class="m red">{ic("warn")}</span><span class="t h red">Refusé par le serveur</span><span class="v red">1</span></div><div class="r"><span class="m"></span><span class="t">{refused[0]}<small>{refused[1]}</small></span></div>' if refused else ''
    sy=('<sc-if value="{{vSync}}" hint-placeholder-val="{{ false }}"><div class="s">'+f'<div class="hd"><button class="m" onClick="{{{{goHome}}}}" aria-label="Retour">{ic("back",28)}</button><div class="n">Envoi au serveur<small>{dev[0]}</small></div></div><div class="pg"><button class="r" onClick="{{{{flip}}}}" role="switch" aria-checked="{{{{netOn}}}}" style="min-height: 64px"><span class="m">{ic("sync")}</span><span class="t"><b>Réseau : {{{{net}}}}</b><small>Touchez pour essayer, dans la maquette</small></span></button>'
    '<div class="in" style="border-bottom: 1px solid #C9D8E8"><div style="font-size: 46px; line-height: 56px; font-weight: 700">{{wait}}</div><p class="h">{{state}}</p></div><sc-for list="{{rows}}" as="w" hint-placeholder-count="3"><div class="r"><span class="m"></span><span class="t">{{w.t}}<small>{{w.s}}</small></span><span class="v">{{w.v}}</span></div></sc-for>'+ref+'<div class="in"><p>{{msg}}</p></div><div style="flex: 1"></div></div><div class="foot"><button class="btn" onClick="{{send}}">Envoyer maintenant</button></div></div></sc-if>')
    js="""base() { return { v: 'home', on: ROWS.length === 0, sent: false, msg: '', ask: false }; }
shell() {
const s = this.state, rows = s.sent ? [] : ROWS, n = rows.length;
return { vHome: s.v === 'home', vMe: s.v === 'me', vSync: s.v === 'sync', goHome: () => this.setState({ v: 'home', ask: false }), goMe: () => this.setState({ v: 'me', ask: false }), goSync: () => this.setState({ v: 'sync', msg: '' }),
wait: String(n), pill: n ? n + ' en attente' : 'À jour', pillCls: n ? 'off' : '', rows: rows.map(([t, a, v]) => ({ t, s: a, v })), net: s.on ? 'allumé' : 'coupé', netOn: s.on ? 'true' : 'false', msg: s.msg,
state: n ? 'à envoyer, gardés sur ce téléphone' : 'rien à envoyer', flip: () => this.setState({ on: !s.on, sent: false, msg: '' }),
send: () => this.setState(!s.on ? { msg: 'Pas de réseau. Rien n’est perdu : l’envoi se fera tout seul.' } : n ? { sent: true, msg: 'Tout est parti.' } : { msg: 'Tout est déjà parti.' }),
askOut: s.ask, canOut: s.ask && n === 0, outText: s.ask ? 'Non, rester' : 'Me déconnecter', out: () => this.setState({ ask: !s.ask }),
outMsg: n ? 'Pas encore possible : ' + n + ' saisies ne sont pas envoyées. Attendez le réseau, sinon elles seraient perdues.' : 'Il faudra du réseau et votre mot de passe pour revenir.' };
}""".replace('ROWS',rj)
    return me+sy,js
def home(name,title,body,who,role,tel,dev,rows=[],refused=None,state='{}',own='',code='M1Depart.dc.html'):
    extra,js=shell(who,role,tel,dev,rows,refused,code)
    page(name,title,'<div style="width: 390px; height: 844px"><sc-if value="{{vHome}}" hint-placeholder-val="{{ true }}">'+body+'</sc-if>'+extra+'</div>',f"""class Component extends DCLogic {{
constructor(p) {{ super(p); this.state = {{ ...this.base(), ...{state} }}; }}
{js}
renderVals() {{ return {{ ...this.shell(), ...this.own() }}; }}
own() {{ {own or 'return {};'} }}
}}""")
home('M1Fondateur','Accueil fondateur',S(hd('GS La Réussite','Mardi 5 janvier, 18~h~40',me=ACC,right=ON)+'<div class="pg">'+r('<span class="h">Encaissé aujourd’hui</span>',icon='cash')+'<div class="big">4~350~000 <em>GNF</em></div>'+r('Caisse A, I.~Camara','2~650~000')+r('Caisse B, F.~Kouyaté','1~700~000')
+r('<span class="h red">Reste dû</span>',sub='142 élèves en retard',icon='late',href=SOON)+'<div class="big red">38~600~000 <em>GNF</em></div>'
'<sc-if value="{{todo}}" hint-placeholder-val="{{ true }}"><div class="r hl" style="border-bottom: 0"><span class="m">'+ic('warn')+'</span><span class="t"><b>Annuler un reçu ?</b><small>A-000118, 150~000, erreur d’élève. Demandé par I.~Camara</small></span></div><div class="in hl two" style="padding-top: 4px; border-bottom: 1px solid #C9D8E8"><button class="btn o" onClick="{{no}}" style="min-height: 54px; font-size: 18px">Non, garder</button><button class="btn" onClick="{{yes}}" style="min-height: 54px; font-size: 18px">Oui, annuler</button></div></sc-if>'
'<sc-if value="{{said}}" hint-placeholder-val="{{ false }}"><div class="r"><span class="m">'+ic('ok')+'</span><span class="t">{{said}}</span><button onClick="{{undo}}" style="min-height: 48px; border: 0; background: transparent; text-decoration: underline">Revenir</button></div></sc-if>'
+r('Écrire aux parents',icon='msg',href=SOON)+'<div class="fill"></div></div>'+nav([('Accueil','home','M1Fondateur.dc.html'),('Argent','cash',SOON),('Élèves','kids',SOON),('École','school',SOON)])),'Elhadj Mamadou Bah','Fondateur','620~00~00~01',('Sans caisse','lecture et décisions'),state="{ said: '' }",own="return { said: this.state.said, todo: !this.state.said, yes: () => this.setState({ said: 'Reçu A-000118 annulé. La trace est gardée.' }), no: () => this.setState({ said: 'Le reçu A-000118 est gardé.' }), undo: () => this.setState({ said: '' }) };")
home('M1Comptable','Accueil comptable',S(hd('Caisse A','Ibrahima Camara',me=ACC,right=OFF)+'<div class="pg">'+r('<span class="h">Aujourd’hui</span>','17 reçus',icon='cash')+'<div class="big">2~650~000 <em>GNF</em></div>'+r('Espèces','2~150~000')+r('Orange Money','500~000')+r('<span class="h">Derniers reçus</span>',icon='note',href=SOON)+r('Alpha Soumah','175~000','A-000123, 10~h~12')+r('Kadiatou Keïta','500~000','A-000122, Orange Money')+r('Fermer la caisse',sub='ce soir, après le dernier paiement',icon='lock',href=SOON)+'<div class="fill"></div></div><div class="foot" style="padding-bottom: 12px"><a class="btn" href="'+SOON+'" style="min-height: 72px; font-size: 24px">Encaisser</a></div>'+nav([('Accueil','home','M1Comptable.dc.html'),('Caisse','cash',SOON),('Impayés','late',SOON),('Élèves','kids',SOON)])),'Ibrahima Camara','Comptable','664~11~22~33',('Caisse~A','reçus numérotés A-000…'),[['Reçu A-000123','Alpha Soumah, 10~h~12','175~000'],['Reçu A-000122','Kadiatou Keïta, 9~h~58','500~000'],['Reçu A-000121','Ousmane Condé, 9~h~40','150~000']],('Remise de Néné Sow','Seul le fondateur accorde une remise.'),code='M1Ouvrir.dc.html')
home('M1Direction','Accueil direction',S(hd('GS La Réussite','Aïssatou Sow, direction',me=ACC,right=ON)+'<div class="pg">'+r('<span class="h">Bulletins du 1er trimestre</span>',icon='note')+'<div class="in" style="border-bottom: 1px solid #C9D8E8"><div style="font-size: 46px; line-height: 56px; font-weight: 700; letter-spacing: -.02em">14 <span style="font-size: 20px; font-weight: 500; letter-spacing: 0">classes prêtes sur 18</span></div><div class="track" style="margin: 8px 0 6px" role="img" aria-label="14 classes sur 18"><div style="width: 78%"></div></div></div>'
+r('<span class="h red">Il manque des notes</span>',icon='warn')+r('8e~A',sub='Mathématiques, 13 notes',href=SOON,v='1',vc='red')+r('8e~B',sub='Anglais, SVT, EPS',href=SOON,v='3',vc='red')+r('10e',sub='Mathématiques, Physique-Chimie',href=SOON,v='2',vc='red')+r('<span class="h">À vérifier</span>',icon='ok')+r('9e~A',sub='toutes les notes sont là',href=SOON)+'<div class="fill"></div></div>'+nav([('Accueil','home','M1Direction.dc.html'),('Notes','note',SOON),('Élèves','kids',SOON),('École','school',SOON)])),'Aïssatou Sow','Direction des études','622~55~66~77',('Sans caisse','bulletins et classes'))
home('M1Secretariat','Accueil secrétariat',S(hd('GS La Réussite','Kadiatou Barry, secrétariat',me=ACC,right=ON)+'<div class="pg">'+r('<span class="h">Élèves inscrits</span>',icon='kids',href=SOON)+'<div class="big">612</div>'+r('<span class="h red">Dossiers à compléter</span>',icon='warn')+r('Sans matricule national','23',href=SOON)+r('Parent sans numéro valable','8',href=SOON)+r('<span class="h">Papiers</span>',icon='print')+r('Listes de classe',href=SOON)+r('Certificat de scolarité',href=SOON)+r('Importer une liste Excel',icon='file',href=SOON)+'<div class="fill"></div></div><div class="foot" style="padding-bottom: 12px"><a class="btn" href="'+SOON+'" style="min-height: 72px; font-size: 24px">Inscrire un élève</a></div>'+nav([('Accueil','home','M1Secretariat.dc.html'),('Élèves','kids',SOON),('Papiers','print',SOON)])),'Kadiatou Barry','Secrétariat','628~44~55~66',('Sans caisse','dossiers des élèves'))
home('M1Enseignant','Accueil enseignant',S(hd('Ousmane Sylla','Mathématiques',me=ACC,right=OFF)+'<div class="pg">'+r('<span class="h">Notes à mettre</span>',icon='pen')
+''.join(f'<a class="r" href="{SOON}" style="min-height: 104px"><span class="m"></span><span class="t"><span style="display: flex; justify-content: space-between; align-items: baseline"><b style="font-size: 24px">{c}</b><span class="{x}">{n}</span></span><small>{d}</small><span class="track" style="display: block; margin-top: 8px"><div style="width: {p}%"></div></span></span>{ic("go",20)}</a>' for c,n,d,p,x in [('8e~A','31 sur 44','Composition du 1er trimestre',70,''),('10e','0 sur 39','Composition du 1er trimestre',0,'red'),('7e~A','48 sur 48','Composition du 1er trimestre',100,'')])
+'<div class="in"><p>Vos notes restent sur le téléphone et partent quand le réseau revient.</p></div><div style="flex: 1"></div></div>'+nav([('Accueil','home','M1Enseignant.dc.html'),('Mes classes','pen',SOON)])).replace('<span class="track" style="display: block; margin-top: 8px"><div','<span class="track" style="display: block; margin-top: 8px"><i').replace('%"></div></span></span>','%; display: block; height: 10px; background: #17181C"></i></span></span>'),'Ousmane Sylla','Enseignant','657~33~22~11',('Sans caisse','notes de ses classes'),[['Notes de 8e~A','Mathématiques, aujourd’hui 9~h~15','12'],['Notes de 8e~A','Mathématiques, hier','19'],['Absent : Camara Aboubacar','8e~A, composition','']],('Note de 7e~A, Néné Sow','Les notes de 7e~A sont fermées. Parlez-en à la direction.'))
home('M1Surveillant','Accueil surveillant',S(hd('GS La Réussite','Moussa Camara, surveillant',me=ACC,right=ON)+'<div class="pg">'+r('<span class="h">Quelle classe ?</span>',icon='kids')+'<div class="in" style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; border-bottom: 1px solid #C9D8E8"><sc-for list="{{classes}}" as="c" hint-placeholder-count="6"><button class="{{c.cls}}" aria-pressed="{{c.on}}" onClick="{{c.pick}}" style="min-height: 56px; font-size: 18px">{{c.n}}</button></sc-for></div>'
'<div class="r"><span class="m">'+ic('ok')+'</span><span class="t h">En règle</span><span style="font-size: 46px; line-height: 64px; font-weight: 700">{{yes}}</span></div><div class="r red"><span class="m">'+ic('warn')+'</span><span class="t h">Pas en règle</span><span style="font-size: 46px; line-height: 64px; font-weight: 700">{{no}}</span></div><div class="in"><p>Liste de ce matin, 7~h~05. Les montants ne sont jamais montrés.</p></div><div style="flex: 1"></div></div><div class="foot"><a class="btn" href="'+SOON+'" style="min-height: 72px; font-size: 24px">Voir la liste</a></div>'),'Moussa Camara','Surveillant','669~10~20~30',('Sans caisse','listes du jour'),state="{ c: '7e A' }",own="const d = { '7e A': [41, 7], '8e A': [39, 5], '8e B': [33, 9], '10e': [37, 2], 'CM1 B': [40, 6], 'CM2 B': [31, 14] }, c = this.state.c;\nreturn { yes: d[c][0], no: d[c][1], classes: Object.keys(d).map((n) => ({ n, cls: n === c ? 'btn' : 'btn o', on: n === c ? 'true' : 'false', pick: () => this.setState({ c: n }) })) };")
# --- compte, synchro, à suivre
for nm,ti,v in (('M1Compte','Mon compte','me'),('M1Synchro','Synchronisation','sync')):
    src=open('project/M1Comptable.dc.html').read().replace("v: 'home', on",f"v: '{v}', on").replace('<title>Accueil comptable',f'<title>{ti}')
    for a,x,z in (('vHome','home',v),):
        src=src.replace('value="{{vHome}}" hint-placeholder-val="{{ true }}"','value="{{vHome}}" hint-placeholder-val="{{ false }}"')
    open(f'project/{nm}.dc.html','w').write(src)
page('M1ASuivre','Écran à venir',S(hd('Pas encore dessiné','Maquette','M1Depart.dc.html')+'<div class="pg"><div class="in" style="padding-top: 40px"><p style="font-size: 26px; line-height: 36px; font-weight: 700">Cet écran arrive dans un prochain module.</p><p style="margin-top: 16px; font-size: 18px; line-height: 28px">Ordre : mon école, élèves, caisse, notes et bulletins, messages.</p></div><div class="fill"></div></div><div class="foot"><a class="btn" href="M1Depart.dc.html">Choisir un autre rôle</a></div>'))
# --- charte
sw=lambda c,n,u,b='':f'<div style="display: flex; align-items: center; gap: 14px"><div style="width: 64px; height: 64px; background: {c}; {b}"></div><div><b>{n}</b><br>{u}</div></div>'
page('Charte2','Charte A + B',f'''<div class="s" style="width: 1280px; height: 1000px; padding: 56px 64px; gap: 36px; overflow: hidden">
<div style="display: flex; align-items: center; gap: 24px; border-bottom: 2px solid #17181C; padding-bottom: 28px">{LOGO(96)}<div><div style="font-size: 44px; line-height: 54px; font-weight: 700">Hailand School</div><div style="font-size: 20px; line-height: 30px">Le registre de l’école, en gros caractères. Logo provisoire : un H tracé sur la ligne du cahier.</div></div></div>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 48px">
<div style="display: flex; flex-direction: column; gap: 16px"><div class="h">Couleurs</div>{sw('#17181C','Encre noire','textes et boutons')}{sw('#B3202A','Encre rouge','seulement ce qui est dû ou refusé')}{sw('#FFF1A6','Surligneur','ce qui attend votre décision')}{sw('#FFFFFF','Papier réglé','lignes bleu pâle, marge rouge','border: 1px solid #C9D8E8')}</div>
<div style="display: flex; flex-direction: column; gap: 10px"><div class="h">Lettres : Lexend</div><div style="font-size: 46px; line-height: 58px; font-weight: 700; letter-spacing: -.02em; white-space: nowrap">2~650~000</div><div>Montants, 46 px</div><div style="font-size: 24px; line-height: 32px; font-weight: 600">Question ou action, 24 px</div><div style="font-size: 20px; line-height: 28px; font-weight: 600">Titre et bouton, 20 px</div><div>Texte courant, 17 px</div><div style="font-size: 15px">Détail, 15 px : jamais plus petit</div></div>
<div style="display: flex; flex-direction: column; gap: 14px"><div class="h">Boutons et saisie</div><span class="btn">Action principale</span><span class="btn o">Autre choix</span><span class="btn no">Pas encore possible</span><label class="f" style="padding: 6px 0 0">Montant reçu<input value="200~000" aria-label="Exemple de montant"></label><div class="two" style="margin-top: 10px"><span class="pill" style="background: #17181C; color: #FFFFFF; padding: 0 14px"><i></i>À jour</span><span class="pill off" style="background: #17181C; color: #FFFFFF; padding: 0 14px"><i></i>3 en attente</span></div></div>
</div>
<div style="border-top: 1px solid #C9D8E8; padding-top: 24px"><div class="h" style="margin-bottom: 16px">Icônes, toujours avec leur mot</div><div style="display: flex; gap: 30px; flex-wrap: wrap">{''.join(f'<span style="display: flex; flex-direction: column; align-items: center; gap: 6px; font-size: 15px">{ic(k,36)}{t}</span>' for k,t in [('home','Accueil'),('cash','Caisse'),('late','Impayés'),('kids','Élèves'),('note','Bulletins'),('pen','Notes'),('msg','Messages'),('school','École'),('print','Papiers'),('sync','Envoi'),('warn','Attention'),('lock','Code')])}</div></div>
<div style="border-top: 1px solid #C9D8E8; padding-top: 24px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 48px"><div><b>La marge sert de repère.</b> L’icône se place à gauche de la ligne rouge, le texte à droite.</div><div><b>Un montant ne se coupe jamais</b> en fin de ligne. Le plus important est le plus gros.</div><div><b>Des mots de tous les jours.</b> « Reste dû », « Fermer la caisse », « Code faux ».</div></div>
</div>''',w=1280,h=1000)
