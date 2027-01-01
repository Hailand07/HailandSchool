const N=()=>{};
module.exports=[['M4Impayes',N],['M4Impayes',v=>v().rows[0].open()],['M4ImpayesFondateur',v=>v().kinds[1].pick()],['M4EnRegle',N],
['M4EnRegle',v=>v().rows[0].open()],['M4EnRegle',(v,ty)=>{v().type(ty('alpha'));v().rows[0].open()}],['M4Verifier',N],['M4Verifier',v=>v().tries[0].pick()],
['M4Verifier',v=>v().tries[1].pick()],['M4Verifier',v=>v().tries[3].pick()],['M4Echeancier',N],['M4Echeancier',v=>{v().give();v().whys[0].pick();for(let i=0;i<5;i++)v().more()}],
['M4Echeancier',v=>{v().give();v().whys[0].pick();for(let i=0;i<5;i++)v().more();v().save()}],['M3Paiements',N],['M1Fondateur',N]];
