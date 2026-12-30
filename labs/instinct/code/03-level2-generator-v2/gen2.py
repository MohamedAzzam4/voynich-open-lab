"""v2: conditioned slots + stem table (Timm-Schinner style adjacency table).

word = prefix(stem[0]) + stem(from a learned stem table) + suffix(stem[-1])
  P(prefix | first stem glyph), P(suffix | last stem glyph), backoff to marginal.
Copying with mutation inside the stem only, as in v1.
"""
import collections, random
import gen
from gen import *

class SlotGen2(SlotGen):
    def fit(self, folios):
        toks=[]
        for fl in folios:
            for line in fl: toks.extend(line)
        seen=set(); copies=0
        for w in toks:
            if w in seen: copies+=1
            seen.add(w)
        self.copy_p=copies/max(1,len(toks))
        self.alpha=sorted({g for w in toks for g in w})
        self.stem_tab=collections.Counter()
        self.pre_by={}; self.suf_by={}
        pre_all={1:collections.Counter(),2:collections.Counter()}
        suf_all={1:collections.Counter(),2:collections.Counter()}
        for w in toks:
            L=len(w)
            if L<3: continue
            pl=1 if L<5 else 2; sl=1 if L<5 else 2
            if L-pl-sl<1: continue
            st=w[pl:L-sl]
            self.stem_tab[st]+=1
            self.pre_by.setdefault(st[0],{1:collections.Counter(),2:collections.Counter()})[pl][w[:pl]]+=1
            self.suf_by.setdefault(st[-1],{1:collections.Counter(),2:collections.Counter()})[sl][w[-sl:]]+=1
            pre_all[pl][w[:pl]]+=1; suf_all[sl][w[-sl:]]+=1
        self.P_pre_all={k:self._nz(v) for k,v in pre_all.items()}
        self.P_suf_all={k:self._nz(v) for k,v in suf_all.items()}
        self.P_pre_by={g:{k:self._nz(v) for k,v in d.items()} for g,d in self.pre_by.items()}
        self.P_suf_by={g:{k:self._nz(v) for k,v in d.items()} for g,d in self.suf_by.items()}
        self.stems=list(self.stem_tab); self.stem_w=[self.stem_tab[s] for s in self.stems]
        return self
    def fresh(self,rng):
        st=rng.choices(self.stems,weights=self.stem_w)[0]
        L=len(st)
        pl=1 if L+2<5 else 2; sl=1 if L+2<5 else 2
        P=self.P_pre_by.get(st[0],{}).get(pl) or self.P_pre_all[pl]
        pre=self._s(P,rng)
        P=self.P_suf_by.get(st[-1],{}).get(sl) or self.P_suf_all[sl]
        suf=self._s(P,rng)
        return tuple(pre)+tuple(st)+tuple(suf)
