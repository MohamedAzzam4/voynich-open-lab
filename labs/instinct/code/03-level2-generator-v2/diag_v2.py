import gen, gen2, random, numpy as np, json
gen.GENCLS=gen2.SlotGen2
F=gen.folio_map(); keys=list(F)
tr=[k for i,k in enumerate(keys) if i%5]; te=[k for i,k in enumerate(keys) if i%5==0]
g=gen2.SlotGen2(mutate_p=0.15).fit([F[k] for k in tr])
R=[];S=[]
for k in te:
    st=[len(l) for l in F[k]]
    s=g.folio(st,random.Random(3))
    a=gen.feat([w for l in F[k] for w in l]); b=gen.feat([w for l in s for w in l])
    if a and b: R.append(a); S.append(b)
kf=sorted(R[0]); mr={k:np.mean([r[k] for r in R]) for k in kf}; ms={k:np.mean([s[k] for s in S]) for k in kf}
print("feature means (real, synth):")
for k in kf: print("  %-9s %.3f  %.3f  gap %+.3f"%(k,mr[k],ms[k],ms[k]-mr[k]))
uni={k:gen.auc([1]*len(S)+[0]*len(R),[s[k] for s in S]+[r[k] for r in R]) for k in kf}
print("univariate AUC:", {k:round(v,2) for k,v in uni.items()})
json.dump(dict(means_real=mr,means_synth=ms,uni=uni),open('gen_v2_diag.json','w'),indent=1,default=str)
