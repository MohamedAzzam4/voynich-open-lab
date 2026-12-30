import random,math
from collections import Counter,defaultdict
import numpy as np
random.seed(41); np.random.seed(41)
lat=open('latin.txt').read()
cut=len(lat)*5//6; train,held=lat[:cut],lat[cut:]
LETTERS=sorted(set(train.replace(' ',''))); L={c:i for i,c in enumerate(LETTERS)}
def H2(seq):
    ctx=Counter(); j=defaultdict(Counter)
    for i in range(1,len(seq)): ctx[seq[i-1]]+=1; j[seq[i-1]][seq[i]]+=1
    N=sum(ctx.values()); return sum(n/N*(-sum(m/n*math.log2(m/n) for m in j[k].values())) for k,n in ctx.items())
def H1(seq):
    c=Counter(seq); n=len(seq); return -sum(v/n*math.log2(v/n) for v in c.values())
def perm():
    p=LETTERS[:]; random.shuffle(p); return {a:b for a,b in zip(LETTERS,p)}
print('Latin held-out: H1 %.3f H2 %.3f'%(H1(held.replace(' ','')),H2(held)))
# A: periodic 3-state substitution (state = position mod 3)
keys=[perm() for _ in range(3)]
ct=''.join(keys[i%3].get(c,c) for i,c in enumerate(held))
print('A periodic 3-state substitution:      H1 %.3f H2 %.3f'%(H1(ct.replace(' ','')),H2(ct)))
# B: state = deterministic function of the plaintext letter (bijective recoding)
k2=perm()
ct2=''.join(k2.get(c,c) for c in held)
print('B state = f(plaintext letter) (bij):   H1 %.3f H2 %.3f'%(H1(ct2.replace(' ','')),H2(ct2)))
# C: autokey: state = f(previous plaintext letter) mod 3
def st(c): return (ord(c)-97)%3 if c!=' ' else 0
ct3=''
prev='a'
for c in held:
    ct3+=keys[st(prev)].get(c,c); prev=c
print('C state = f(previous plaintext letter): H1 %.3f H2 %.3f'%(H1(ct3.replace(' ','')),H2(ct3)))
# C2: autokey over 2 previous letters (9 states)
keys9=[perm() for _ in range(9)]
ct4='';p1='a';p2='a'
for c in held:
    s=((ord(p1)-97)%3)*3+((ord(p2)-97)%3) if p1!=' ' and p2!=' ' else 0
    ct4+=keys9[s].get(c,c); p2=p1; p1=c
print('C2 state = f(two previous plaintext letters): H1 %.3f H2 %.3f'%(H1(ct4.replace(' ','')),H2(ct4)))
# D: random switching (state is a Markov chain, independent of plaintext)
def mkstate(n):
    s=0; out=[]
    for _ in range(n):
        if random.random()<0.2: s=random.randrange(3)
        out.append(s)
    return out
S=mkstate(len(held))
ct5=''.join(keys[s].get(c,c) for c,s in zip(held,S))
print('D random switching (independent):      H1 %.3f H2 %.3f'%(H1(ct5.replace(' ','')),H2(ct5)))
# E: switch state only at word boundaries (state = f(word), i.e. function of plaintext context)
words=held.split(); ct6=[]; s=0
for w in words:
    s=random.randrange(3) if False else (len(w)%3)
    ct6.append(''.join(keys[s].get(c,c) for c in w))
ct6=' '.join(ct6)
print('E state = f(word length) (plaintext):  H1 %.3f H2 %.3f'%(H1(ct6.replace(' ','')),H2(ct6)))
