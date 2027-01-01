const N=()=>{};
module.exports=[['M4Caisse',N],['M4Encaisser',N],['M4Encaisser',v=>v().found[0].pick()],['M4Encaisser',(v)=>{v().found[0].pick();for(const k of ['2','000','000'])v().keys.find(x=>x.t===k).p()}],
['M4Reference',(v,ty)=>{v().typeRef(ty('OM-900122'));v().seen()}],['M4Recu',N],['M4Recu',v=>v().send()],['M4Recus',N],
['M4Recus',v=>v().rows[5].open()],['M4Annuler',N],['M4Annulations',N],['M4Annulations',v=>v().yes()],
['M4Cloture',(v,ty)=>v().rows[0].type(ty('107'))],['M4Cloture',(v,ty)=>{v().rows[0].type(ty('107'));v().next()}],['M4Cloture',(v,ty)=>{v().rows[0].type(ty('107'));v().rows[1].type(ty('1'));v().next()}],['M4Cloture',(v,ty)=>{v().rows[0].type(ty('107'));v().rows[1].type(ty('1'));v().next();v().close()}]];
