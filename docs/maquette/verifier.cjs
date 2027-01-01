// vérifie que toutes les variables existent et joue les actions clés
const fs=require('fs');const L=(f)=>{const h=fs.readFileSync(`project/${f}.dc.html`,'utf8'),js=h.split("data-props='")[1].split("'>").slice(1).join("'>").split('</script>')[0];
const c=new (new Function('DCLogic',js+';return Component')(class{constructor(p){this.props=p||{}}setState(o){Object.assign(this.state,o)}}))({});const v=c.renderVals();
for(const m of h.matchAll(/\{\{\s*([a-zA-Z]\w*)[^}]*\}\}/g))if(!['true','false','k','c','w','x'].includes(m[1])&&!(m[1] in v))throw f+' '+m[1];for(const m of h.matchAll(/href="([^"#{]+dc\.html)"/g))if(!fs.existsSync('project/'+m[1]))throw f+' '+m[1];return()=>c.renderVals()};
fs.readdirSync('project').filter(x=>/^M\d.*html/.test(x)).forEach(x=>L(x.slice(0,-8)));
let v=L('M2Classes');v().add();v().create();console.log(v().count,v().rows.at(-1).n);v().rows[0].open();v().subs[0].more();console.log(v().cn,v().total,v().noProf);v().assign();console.log(v().noProf);
v=L('M2Frais');console.log(v().total);v().iMore();v().mMore();console.log(v().total,v().warn);v().ways[1].pick();console.log(v().part,v().unit);v().save();console.log(v().note);
v=L('M2Notes');console.log(v().avg);v().cycles[0].pick();console.log(v().avg,v().pass);
v=L('M2Annee');v().kinds[1].pick();console.log(v().msg.slice(0,20));v().go();v().yes();console.log(v().terms.map(x=>x.s).join());
v=L('M2Matieres');v().type({target:{value:'eps'}});console.log(v().dup);v().type({target:{value:'arabe'}});v().add();console.log(v().count,v().rows.at(-1).n);
v=L('M2Equipe');v().rows[1].open();v().askCut();v().yes();console.log(v().seen);v().askOut();v().yes();console.log(v().count,v().msg);v().add();v().create();console.log(v().err);v().setN({target:{value:'Sira Diaby'}});v().setT({target:{value:'620 00 00 01'}});console.log(v().err);v().setT({target:{value:'655 44 33 22'}});v().create();v().finish();console.log(v().count,v().msg);
