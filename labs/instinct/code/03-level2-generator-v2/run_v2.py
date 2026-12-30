import gen, json
gen.GENCLS=gen.SlotGen
F=gen.folio_map()
import gen2
gen.GENCLS=gen2.SlotGen2
print("=== v2: conditioned slots + stem table ===")
r=gen.run(F,'v2_voynich_all')
L=gen.latin_chunks(F)
r2=gen.run(L,'v2_LATIN_control')
json.dump(dict(voy=r,latin=r2),open('gen_v2.json','w'),indent=1,default=str)
