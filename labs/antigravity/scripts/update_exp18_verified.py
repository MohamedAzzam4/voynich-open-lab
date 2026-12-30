import requests, re, unicodedata, json, sys
from pathlib import Path
sys.path.insert(0, r'C:\Users\LOQ\.gemini\antigravity\brain\a6199dfa-31e3-48ca-8c9c-67bd0e7ebccc\scratch\crib_lab')
from run_round5_experiments import full_8dim_fingerprint

hdr = {'User-Agent': 'VoynichResearchBot/1.0'}

def wiki_words(lang, titles, mode='latin'):
    wds = []
    for title in titles:
        try:
            r2 = requests.get(f'https://{lang}.wikipedia.org/w/api.php',
                              params={'action':'query','prop':'extracts','explaintext':1,'titles':title,'format':'json'},
                              timeout=8, headers=hdr)
            if r2.status_code != 200 or not r2.text.strip().startswith('{'):
                continue
            for pg in r2.json().get('query',{}).get('pages',{}).values():
                txt = pg.get('extract', '')
                if mode == 'latin':
                    norm = ''.join(c for c in unicodedata.normalize('NFD', txt) if unicodedata.category(c) != 'Mn')
                    wds.extend([w.lower() for w in re.findall(r'[a-zA-Z]+', norm)])
                elif mode == 'hebrew':
                    he_map = {chr(0x05D0 + j): c for j, c in enumerate('AbgdhwzXtykklmmnnsEppccqrSt')}
                    for rw in re.findall(r'[\u05D0-\u05EA]+', txt):
                        hw = ''.join(he_map.get(c,'') for c in rw)
                        if hw: wds.append(hw)
        except Exception:
            pass
    return wds

res = []
for lang, label, titles, mode in [
    ('haw', 'Hawaiian (Austronesian Open-Syllable CV)', ['Hawaiʻi','Honolulu','ʻŌlelo Hawaiʻi','Moana Pākīpika','Mahina','Lā','Pua','Lāʻau','Kai','Mauna','Kamehameha I','Liliʻuokalani','ʻĀina','Wai','Hōkū','Maui','Oʻahu','Kauaʻi'], 'latin'),
    ('tr',  'Turkish (Agglutinative + Vowel Harmony)', ['Tıp','Bitki','Botanik','Eczacılık','Astronomi','İbn-i Sina','Şifalı bitkiler'], 'latin'),
    ('he',  'Hebrew (Semitic Abjad — Medical/Botanical)', ['רפואה','צמח','בוטניקה','רוקחות','אסטרונומיה'], 'hebrew'),
    ('vi',  'Vietnamese (Monosyllabic Isolating Onset-Coda)', ['Y học','Thực vật','Dược học','Thiên văn học','Thảo dược'], 'latin'),
]:
    w = wiki_words(lang, titles, mode)
    print(f'{label}: fetched {len(w)} words, sample={w[:8]}')
    if len(w) >= 1000:
        fp = full_8dim_fingerprint(w, label)
        res.append(fp)

p = Path(r'C:\Users\LOQ\.gemini\antigravity\brain\a6199dfa-31e3-48ca-8c9c-67bd0e7ebccc\scratch\crib_lab\round5_experiments_results.json')
d = json.loads(p.read_text(encoding='utf-8'))
clean_rows = [r for r in d['EXP18_typological_benchmark'] if 'Polynesian' not in r['language'] and 'Hungarian' not in r['language']]
clean_rows.extend(res)
d['EXP18_typological_benchmark'] = clean_rows
p.write_text(json.dumps(d, indent=2), encoding='utf-8')
print('\n=== VERIFIED WORLD LANGUAGES BENCHMARK ===')
for r in clean_rows:
    print(f"  {r['language']:48s} | H1={r['H1']:.2f} H2={r['H2']:.2f} | len={r['mean_len']:.2f} skew={r['skew']:+.2f} | pos={r['pos_spec_pct']:4.1f}% | bMI={r['boundary_MI']:.4f} | LZ/w={r['lzma_bits_per_word']:5.2f} (+{r['seq_gain_bits_per_word']:.2f})")
