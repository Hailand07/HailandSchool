// rend les états cachés des écrans : node etats.cjs sortie.png, liste dans etats.json.js
const {chromium}=require('playwright'),fs=require('fs');
const load=f=>{const h=fs.readFileSync(`project/${f}.dc.html`,'utf8'),js=h.split("data-props='")[1].split("'>").slice(1).join("'>").split('</script>')[0];const c=new (new Function('DCLogic',js+';return Component')(class{constructor(p){this.props=p||{}}setState(o){Object.assign(this.state,o)}}))({});return{t:h.split('</helmet>')[1].split('</x-dc>')[0],v:()=>c.renderVals()}};
const get=(s,k)=>k.trim().split('.').reduce((a,x)=>a==null?a:a[x],s);
const ren=(t,s)=>{let o='',i=0;const re=/<sc-(if|for)\b([^>]*)>/g;for(;;){re.lastIndex=i;const m=re.exec(t);if(!m){o+=t.slice(i);break}
o+=t.slice(i,m.index);let d=1,p=re.lastIndex;const r2=new RegExp(`<(/?)sc-${m[1]}\\b[^>]*>`,'g');r2.lastIndex=p;let q;while(d&&(q=r2.exec(t)))d+=q[1]?-1:1;const inner=t.slice(p,q.index);
if(m[1]==='if'){if(get(s,m[2].match(/value="\{\{([^}]*)\}\}"/)[1]))o+=ren(inner,s)}else{const as=m[2].match(/as="(\w+)"/)[1];(get(s,m[2].match(/list="\{\{([^}]*)\}\}"/)[1])||[]).forEach(x=>o+=ren(inner,{...s,[as]:x}))}i=r2.lastIndex}
return o.replace(/\{\{([^}]*)\}\}/g,(_,k)=>{const v=get(s,k);return typeof v==='function'||v==null?'':String(v)})};
(async()=>{const list=require(process.cwd()+'/'+process.argv[3]),css=fs.readFileSync('project/hs.css','utf8');const ty=x=>({target:{value:x}});
const html=list.map(([f,go])=>{const l=load(f);go(l.v,ty);return `<div style="width:390px;height:844px;overflow:hidden;flex:none">${ren(l.t,l.v())}</div>`}).join('');
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1620,height:Math.ceil(list.length/4)*860}});
await p.setContent(`<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700&display=swap" rel="stylesheet"><style>body{margin:0;display:flex;flex-wrap:wrap;gap:12px;background:#777}${css}</style>${html}`,{waitUntil:'networkidle'});
console.log(await p.evaluate(()=>[...document.querySelectorAll('.s *')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'&&e.clientWidth).map(e=>e.className+':'+e.textContent.slice(0,40))));
await p.screenshot({path:process.argv[2]});await b.close()})()
