const ins=(v,ty)=>{v().setPn(ty('Aminata'));v().setFn(ty('Diallo'));v().sex[0].pick();v().setDn(ty('03022015'));v().next()};
module.exports=[
['M3Inscrire',(v,ty)=>{v().setPn(ty('Mariama'));v().setFn(ty('Diallo'));v().next()}],
['M3Inscrire',(v,ty)=>{ins(v,ty);v().classes[1].pick()}],
['M3Inscrire',(v,ty)=>{ins(v,ty);v().classes[1].pick();v().next();v().setPt(ty('622 33 44 55'));v().next()}],
['M3Inscrire',(v,ty)=>{ins(v,ty);v().classes[1].pick();v().next();v().setPt(ty('622 33 44 55'));v().setGn(ty('Thierno Diallo'));v().rel[0].pick();v().next()}],
['M3Import',v=>{v().pick();v().to2()}],['M3Import',v=>{v().pick();v().to2();v().cols[3].turn();v().to3()}],
['M3Reinscrire',v=>{v().all();v().go()}],['M3Papiers',v=>{v().kinds[1].pick();v().print()}],
['M3ElevesSecretariat',v=>v().rows[4].open()],['M3ElevesSecretariat',v=>{v().rows[0].open();v().askLeave()}],['M3ElevesSecretariat',v=>v().openMore()],['M3ElevesCaisse',v=>v().rows[0].open()]];
