#!/usr/bin/env python3
"""Wave 19 lane B: the experiments.

    python3 w19brun.py anatomy     the stock's own anatomy on ZL3b
    python3 w19brun.py control     the 24 real corpora, three normalisations
    python3 w19brun.py relined     the same, on the manuscript's line lengths
    python3 w19brun.py closed      saturation and half-split, every corpus
    python3 w19brun.py position    where in the line, and neighbour diversity
    python3 w19brun.py it2a        the second transcription
    python3 w19brun.py iid         the unigram-only control
    python3 w19brun.py decomp      the 82 per cent, taken apart
    python3 w19brun.py withdraw    the sentences this forces the branch to change

Every number in the lane's README comes from one of these files.
"""
import json
import os
import statistics
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w19blib as B                                                  # noqa: E402
import w13lib as B13                                                 # noqa: E402
import w10lib as L                                                   # noqa: E402

DATA, TAB = B.DATA, B.TAB
REPS = int(os.environ.get('W19_REPS', '60'))


def dump(name, obj):
    p = os.path.join(DATA, name)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, sort_keys=True)
    print('wrote', p)


def csv(name, header, rows):
    p = os.path.join(TAB, name)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join('' if r.get(k) is None else str(r.get(k))
                             for k in header) + '\n')
    print('wrote', p)


# ---------------------------------------------------------------------------
# 1. the anatomy of the stock on ZL3b
# ---------------------------------------------------------------------------

def anatomy():
    lines = B.manu_lines()
    P = B.stock_of(lines)
    rep, freq, rank, cnt = P['rep'], P['freq'], P['rank'], P['cnt']
    words = list(P['words'])
    top70 = [w for w, _ in freq.most_common(70)]
    S, T = set(words), set(top70)
    out = dict(
        corpus=dict(n=sum(freq.values()), lines=len(lines), types=len(freq)),
        stock=dict(rep=len(rep), occ=sum(cnt[t] for t in rep),
                   excess=sum(cnt[t] for t in rep) - len(rep),
                   words=len(words)),
        head=B.head_profile(words, freq, rank),
        slot_rank=B.slot_rank_share(rep, cnt, rank),
        top70=dict(n=len(T), overlap=len(S & T),
                   in_stock_not_top70=[w for w in sorted(S - T, key=lambda w: rank[w])],
                   in_top70_not_stock=[w for w in sorted(T - S, key=lambda w: rank[w])],
                   stock_words=sorted(S, key=lambda w: rank[w])),
        glyphs=B.glyph_classes(words, freq),
        letters=B.letter_profile(words, freq),
        position=B.position_profile(words, freq, lines),
        placement=B.trigram_placement(rep, lines),
        shape=B.trigram_shape(rep, cnt),
        structure=dict(modal=B._structure(lines, rep, cnt)["modal"], n=len(rep)),
        words_table=[dict(w=w, count=freq[w], rank=rank[w],
                          final=L.lastg(w), onset=L.onset(w),
                          family=B.stem_of(w), glyphs=L.glen(w),
                          ini=sum(1 for Ln in lines if Ln and Ln[0] == w),
                          fin=sum(1 for Ln in lines if Ln and Ln[-1] == w),
                          types_in=sum(1 for t in rep if w in t))
                     for w in sorted(S, key=lambda w: rank[w])],
        types_table=[dict(t=' '.join(t), count=cnt[t],
                          chain=B13.chain_expectation(lines, rep)[t])
                     for t in sorted(rep, key=lambda t: (-cnt[t], t))],
    )
    dump('e01_anatomy.json', out)
    csv('t01_stock.csv',
        ['w', 'count', 'rank', 'final', 'onset', 'family', 'glyphs', 'ini', 'fin', 'types_in'],
        out['words_table'])
    csv('t02_types.csv', ['t', 'count', 'chain'], out['types_table'])


# ---------------------------------------------------------------------------
# 2. the control: 24 real corpora at the same size, three normalisations
# ---------------------------------------------------------------------------

def one_corpus(tag, lines, page_b, quire_b, reps=REPS):
    """The three normalisations of one corpus: its own stock, the 110 most
    repeated types, and the types up to 240 occurrences."""
    P = B.stock_of(lines)
    full = B.profile(lines, page_b, quire_b, reps=reps)
    k110 = B.size_matched(P, 110)
    occ240 = B.occurrence_matched(P, 240)
    out = dict(full=full,
               top110=B.profile(lines, page_b, quire_b, reps=reps, stock=k110),
               occ240=B.profile(lines, page_b, quire_b, reps=reps, stock=occ240),
               n_types_top110=len(k110), n_types_occ240=len(occ240),
               occ_of_occ240=sum(P['cnt'][t] for t in occ240))
    return out


def control(relined=False, only=None, name='e02_control.json',
            table='t03_control.csv', merge=False):
    C = B.corpora(reline_manu=relined)
    res = {}
    for tag, lines in C.items():
        if only and tag not in only:
            continue
        if tag in B.MANU:
            pg, qb = B.manu_blocks(tag)
        else:
            pg = B.arith_blocks(lines, B.N_PAGES)
            qb = B.arith_blocks(lines, B.N_QUIRES)
        res[tag] = one_corpus(tag, lines, pg, qb)
        print('  done', tag, flush=True)
    if merge:
        part = os.path.join(DATA, name)
        if os.path.exists(part):
            old = json.load(open(part, encoding='utf-8'))
            old.update(res)
            res = old
    res['_meta'] = dict(reps=REPS, relined=relined,
                        n_corpora=len([k for k in res if not k.startswith('_')]))
    dump(name, res)
    rows = []
    for tag, r in res.items():
        if tag.startswith('_'):
            continue
        for norm in ('full', 'top110', 'occ240'):
            p = r[norm]
            rows.append(dict(corpus=tag, norm=norm, rep=p['rep'], occ=p['occ'],
                             words=p['words'],
                             median_rank=p['head']['median_rank'],
                             head_overlap=p['head']['head_overlap'],
                             mass_share=p['head']['mass_share'],
                             head_mass_share=p['head']['head_mass_share'],
                             mass_ratio=p['head']['mass_ratio'],
                             chain_ratio=p['chain_ratio'],
                             modal=p['structure']['modal'] / max(1, p['structure']['n']),
                             share_mean=p['structure']['share_mean'],
                             page_ratio=p['locality']['page_ratio'],
                             quire_ratio=p['locality']['quire_ratio'],
                             pos_ini=p['position']['stock']['ini'],
                             pos_fin=p['position']['stock']['fin'],
                             pos_int=p['position']['stock']['int'],
                             first_ratio=p['letters']['first_ratio'],
                             last_ratio=p['letters']['last_ratio'],
                             mean_len=p['letters']['mean_len'],
                             nb_delta=p['neighbours']['stock_delta_median'],
                             nb_pctile=p['neighbours']['stock_pctile_median'],
                             nb_resid=p['neighbours']['stock_resid_median'],
                             so_excess=(p['second_order'] or {}).get('excess'),
                             so_excess_stock=(p['second_order_stock'] or {}).get('excess'),
                             so_obs=(p['second_order'] or {}).get('obs')))
    csv(table, ['corpus', 'norm', 'rep', 'occ', 'words', 'median_rank',
                'head_overlap', 'mass_share', 'head_mass_share', 'mass_ratio',
                'chain_ratio', 'modal', 'share_mean', 'page_ratio',
                'quire_ratio', 'pos_ini', 'pos_fin', 'pos_int', 'first_ratio',
                'last_ratio', 'mean_len', 'nb_delta', 'nb_pctile', 'nb_resid',
                'so_excess', 'so_excess_stock', 'so_obs'], rows)


# ---------------------------------------------------------------------------
# 3. closed class: saturation and half-split
# ---------------------------------------------------------------------------

def closed():
    C = B.corpora()
    out = {}
    rows = []
    for tag, lines in C.items():
        P = B.stock_of(lines)
        sat = B.saturation(lines, P['rep'])
        hs = B.half_split_words(lines, P['rep'])
        out[tag] = dict(saturation=sat, half_split=hs)
        rows.append(dict(corpus=tag, rep=sat['total_words'], types=sat['total_types'],
                         stock_at_half=sat['stock_at_half'],
                         stock_share_half=sat['stock_at_half'] / max(1, sat['total_words']),
                         types_at_half=sat['types_at_half'],
                         types_share_half=sat['types_at_half'] / max(1, sat['total_types']),
                         stock_both=hs['stock_both'], stock_both_share=hs['stock_both_share'],
                         top70_both_share=hs['top70_both_share'],
                         vocab_both_share=hs['vocab_both_share'],
                         rep_both_share=hs['rep_both_share']))
        print('  done', tag, flush=True)
    dump('e03_closed.json', out)
    csv('t04_closed.csv', ['corpus', 'rep', 'types', 'stock_at_half',
                           'stock_share_half', 'types_at_half', 'types_share_half',
                           'stock_both', 'stock_both_share', 'top70_both_share',
                           'vocab_both_share', 'rep_both_share'], rows)


# ---------------------------------------------------------------------------
# 4. where in the line, and neighbour diversity
# ---------------------------------------------------------------------------

def position():
    C = B.corpora()
    out = {}
    rows = []
    for tag, lines in C.items():
        P = B.stock_of(lines)
        words = list(P['words'])
        pos = B.position_profile(words, P['freq'], lines)
        plc = B.trigram_placement(P['rep'], lines)
        nb = B.neighbour_bands(lines, P['freq'], words)
        nb.pop('rows', None)
        freq = P['freq']
        top70 = [w for w, _ in freq.most_common(70)]
        nb70 = B.neighbour_bands(lines, freq, top70)
        nb70.pop('rows', None)
        out[tag] = dict(position=pos, placement=plc,
                        neighbours=dict(stock=nb, top70=nb70))
        rows.append(dict(corpus=tag,
                         stock_ini=pos['stock']['ini'], stock_fin=pos['stock']['fin'],
                         stock_int=pos['stock']['int'],
                         corpus_ini=pos['corpus']['ini'], corpus_fin=pos['corpus']['fin'],
                         start0=plc['from_start'].get(0), start0_all=plc['from_start_all'].get(0),
                         end0=plc['from_end'].get(0), end0_all=plc['from_end_all'].get(0),
                         nb_delta=nb['stock_delta_median'],
                         nb_pctile=nb['stock_pctile_median'],
                         nb_resid=nb['stock_resid_median'],
                         nb70_delta=nb70['stock_delta_median'],
                         nb70_resid=nb70['stock_resid_median'],
                         nb70_pctile=nb70['stock_pctile_median']))
        print('  done', tag, flush=True)
    dump('e04_position.json', out)
    csv('t05_position.csv', ['corpus', 'stock_ini', 'stock_fin', 'stock_int',
                             'corpus_ini', 'corpus_fin', 'start0', 'start0_all',
                             'end0', 'end0_all', 'nb_delta', 'nb_pctile',
                             'nb_resid', 'nb70_delta', 'nb70_resid',
                             'nb70_pctile'], rows)


# ---------------------------------------------------------------------------
# 5. the second transcription
# ---------------------------------------------------------------------------

def it2a():
    zl = B.manu_lines('voynich')
    it = B.manu_lines('it2a')
    Pz, Pi = B.stock_of(zl), B.stock_of(it)
    Sz = {w for t in Pz['rep'] for w in t}
    Si = {w for t in Pi['rep'] for w in t}
    Tz, Ti = set(Pz['rep']), set(Pi['rep'])
    vocab_i = set(Pi['freq'])
    out = dict(
        zl=dict(rep=len(Tz), words=len(Sz), occ=sum(Pz['cnt'][t] for t in Tz)),
        it=dict(rep=len(Ti), words=len(Si), occ=sum(Pi['cnt'][t] for t in Ti)),
        words_overlap=len(Sz & Si),
        words_overlap_share_of_it=len(Sz & Si) / len(Si),
        words_overlap_share_of_zl=len(Sz & Si) / len(Sz),
        it_words_in_zl_vocab=sum(1 for w in Si if w in Pz['freq']) / len(Si),
        zl_words_in_it_vocab=sum(1 for w in Sz if w in Pi['freq']) / len(Sz),
        types_overlap=len(Tz & Ti),
        types_overlap_share_of_it=len(Tz & Ti) / len(Ti),
        only_it=sorted(Si - Sz), only_zl=sorted(Sz - Si),
        shared=sorted(Sz & Si),
        head_zl=B.head_profile(list(Sz), Pz['freq'], Pz['rank']),
        head_it=B.head_profile(list(Si), Pi['freq'], Pi['rank']),
        glyphs_zl=B.glyph_classes(list(Sz), Pz['freq']),
        glyphs_it=B.glyph_classes(list(Si), Pi['freq']),
        position_zl=B.position_profile(list(Sz), Pz['freq'], zl),
        position_it=B.position_profile(list(Si), Pi['freq'], it),
    )
    dump('e05_it2a.json', out)
    csv('t06_it2a.csv', ['side', 'rep', 'words', 'occ', 'median_rank',
                         'head_overlap', 'mass_share', 'mass_ratio',
                         'pos_ini', 'pos_fin', 'pos_int'],
        [dict(side='ZL3b', rep=out['zl']['rep'], words=out['zl']['words'],
              occ=out['zl']['occ'], median_rank=out['head_zl']['median_rank'],
              head_overlap=out['head_zl']['head_overlap'],
              mass_share=out['head_zl']['mass_share'],
              mass_ratio=out['head_zl']['mass_ratio'],
              pos_ini=out['position_zl']['stock']['ini'],
              pos_fin=out['position_zl']['stock']['fin'],
              pos_int=out['position_zl']['stock']['int']),
         dict(side='IT2a', rep=out['it']['rep'], words=out['it']['words'],
              occ=out['it']['occ'], median_rank=out['head_it']['median_rank'],
              head_overlap=out['head_it']['head_overlap'],
              mass_share=out['head_it']['mass_share'],
              mass_ratio=out['head_it']['mass_ratio'],
              pos_ini=out['position_it']['stock']['ini'],
              pos_fin=out['position_it']['stock']['fin'],
              pos_int=out['position_it']['stock']['int'])])


# ---------------------------------------------------------------------------
# 6. the unigram-only control
# ---------------------------------------------------------------------------

def iid(seeds=(1, 2, 3, 4, 5)):
    lines = B.manu_lines()
    P = B.stock_of(lines)
    real = {w for t in P['rep'] for w in t}
    out = dict(real=dict(rep=len(P['rep']),
                         words=len(real),
                         occ=sum(P['cnt'][t] for t in P['rep'])),
               seeds=[])
    for s in seeds:
        g = B.iid_lines(lines, s)
        Pg = B.stock_of(g)
        Wg = {w for t in Pg['rep'] for w in t}
        hp = B.head_profile(list(Wg), Pg['freq'], Pg['rank'])
        st = B._structure(g, Pg['rep'], Pg['cnt'])
        out['seeds'].append(dict(
            seed=s, rep=len(Pg['rep']),
            occ=sum(Pg['cnt'][t] for t in Pg['rep']),
            words=len(Wg),
            median_rank=hp['median_rank'], head_overlap=hp['head_overlap'],
            mass_ratio=hp['mass_ratio'],
            chain_ratio=(sum(Pg['cnt'][t] for t in Pg['rep']) /
                         sum(B13.chain_expectation(g, Pg['rep']).values())),
            modal=st['modal'] / max(1, st['n']), share_mean=st['share_mean'],
            overlap_real=len(Wg & real) / len(real),
            rep_overlap_real=len(Pg['rep'] & P['rep']) / len(P['rep']),
            position=B.position_profile(list(Wg), Pg['freq'], g)['stock']))
        print('  seed', s, 'rep', len(Pg['rep']), 'words', len(Wg), flush=True)
    dump('e06_iid.json', out)
    csv('t07_iid.csv', ['seed', 'rep', 'occ', 'words', 'median_rank',
                        'head_overlap', 'mass_ratio', 'chain_ratio', 'modal',
                        'share_mean', 'overlap_real', 'rep_overlap_real'],
        [dict(seed=r['seed'], rep=r['rep'], occ=r['occ'], words=r['words'],
              median_rank=r['median_rank'], head_overlap=r['head_overlap'],
              mass_ratio=r['mass_ratio'], chain_ratio=r['chain_ratio'],
              modal=r['modal'], share_mean=r['share_mean'],
              overlap_real=r['overlap_real'],
              rep_overlap_real=r['rep_overlap_real']) for r in out['seeds']])


# ---------------------------------------------------------------------------
# 7. the 82 per cent, taken apart
# ---------------------------------------------------------------------------

def decomp():
    """Wave 17's own decomposition file, re-read: the share of the distributional
    bits that sits on the top-70 words against the share that sits on wave 13's
    stock words.  If the two slices are the same slice, the 'stock' in that
    sentence is the frequency head wearing its name."""
    src = os.path.join(B.LAB, 'wave17', 'distributional', 'data', 'e03_pairs.json')
    d = json.load(open(src, encoding='utf-8'))
    rows = []
    for tag, v in d.items():
        if not isinstance(v, dict):
            continue
        for arm in ('iid', 'line'):
            a = v.get('arms', {}).get(arm)
            if not a:
                continue
            h = a.get('head70') or {}
            s = a.get('stock') or {}
            rows.append(dict(corpus=tag, arm=arm,
                             head_bits=h.get('bits_share'), head_mass=h.get('mass_share'),
                             head_pairs=h.get('pairs'),
                             stock_bits=s.get('bits_share'), stock_mass=s.get('mass_share'),
                             stock_pairs=s.get('pairs'),
                             gap=(None if (s.get('bits_share') is None or
                                           h.get('bits_share') is None)
                                  else s['bits_share'] - h['bits_share'])))
    zl = B.stock_of(B.manu_lines())
    words = list(zl['words'])
    top70 = [w for w, _ in zl['freq'].most_common(70)]
    overlap = len(set(words) & set(top70))
    out = dict(rows=rows, zl_stock_words=len(words), zl_top70=len(top70),
               zl_overlap=overlap,
               zl_overlap_share=overlap / len(words),
               zl_top70_not_stock=[w for w in top70 if w not in set(words)],
               zl_stock_not_top70=[w for w in words if w not in set(top70)])
    dump('e07_decomp.json', out)
    csv('t08_decomp.csv', ['corpus', 'arm', 'head_bits', 'head_mass', 'head_pairs',
                           'stock_bits', 'stock_mass', 'stock_pairs', 'gap'], rows)


# ---------------------------------------------------------------------------
# 7b. the stock against the top-K frequency words of the same corpus
# ---------------------------------------------------------------------------

def topk():
    """The normalisation that matters most: the stock's words against the
    corpus's own top-K words, K = the number of stock words.  If the two sets
    behave the same on every measure, the stock is the frequency head under
    another name."""
    C = B.corpora()
    out, rows = {}, []
    for tag, lines in C.items():
        P = B.stock_of(lines)
        S = list(P['words'])
        K = len(S)
        T = [w for w, _ in P['freq'].most_common(K)]
        row = dict(corpus=tag, K=K, overlap=len(set(S) & set(T)),
                   overlap_share=len(set(S) & set(T)) / K if K else None)
        for name, W in (('stock', S), ('topk', T)):
            lp = B.letter_profile(W, P['freq'])
            pp = B.position_profile(W, P['freq'], lines)
            nb = B.neighbour_bands(lines, P['freq'], W)
            row[name + '_first_ratio'] = lp['first_ratio']
            row[name + '_last_ratio'] = lp['last_ratio']
            row[name + '_mean_len'] = lp['mean_len']
            row[name + '_ini'] = pp['stock']['ini']
            row[name + '_fin'] = pp['stock']['fin']
            row[name + '_nb_resid'] = nb['stock_resid_median']
            row[name + '_mass'] = sum(P['freq'][w] for w in W) / sum(P['freq'].values())
        rows.append(row)
        print('  done', tag, flush=True)
    dump('e09_topk.json', out | {'rows': rows})
    keys = ['corpus', 'K', 'overlap', 'overlap_share',
            'stock_first_ratio', 'topk_first_ratio',
            'stock_last_ratio', 'topk_last_ratio',
            'stock_mean_len', 'topk_mean_len',
            'stock_ini', 'topk_ini', 'stock_fin', 'topk_fin',
            'stock_nb_resid', 'topk_nb_resid', 'stock_mass', 'topk_mass']
    csv('t09_topk.csv', keys, rows)


# ---------------------------------------------------------------------------
# 8. the sentences this forces
# ---------------------------------------------------------------------------

def withdraw():
    """Assembled from the data files, so the wording cannot drift from them."""
    ctrl = json.load(open(os.path.join(DATA, 'e02_control.json'), encoding='utf-8'))
    rel = json.load(open(os.path.join(DATA, 'e02_relined.json'), encoding='utf-8'))
    dec = json.load(open(os.path.join(DATA, 'e07_decomp.json'), encoding='utf-8'))
    it = json.load(open(os.path.join(DATA, 'e05_it2a.json'), encoding='utf-8'))

    def ranges(d, key, norm='full', skip_manu=True):
        v = []
        for tag, r in d.items():
            if tag.startswith('_'):
                continue
            if skip_manu and tag in B.MANU:
                continue
            p = r[norm]
            x = p
            for k in key.split('.'):
                if x is None:
                    break
                x = x.get(k) if isinstance(x, dict) else None
            if isinstance(x, (int, float)):
                v.append(x)
        return (min(v), statistics.median(v), max(v)) if v else None

    out = dict(
        head_overlap_real=ranges(ctrl, 'head.head_overlap'),
        median_rank_real=ranges(ctrl, 'head.median_rank'),
        mass_ratio_real=ranges(ctrl, 'head.mass_ratio'),
        chain_ratio_real=ranges(ctrl, 'chain_ratio'),
        share_mean_real=ranges(ctrl, 'structure.share_mean'),
        page_ratio_real=ranges(ctrl, 'locality.page_ratio'),
        quire_ratio_real=ranges(ctrl, 'locality.quire_ratio'),
        top110_head_overlap_real=ranges(ctrl, 'head.head_overlap', 'top110'),
        top110_median_rank_real=ranges(ctrl, 'head.median_rank', 'top110'),
        top110_chain_ratio_real=ranges(ctrl, 'chain_ratio', 'top110'),
        occ240_chain_ratio_real=ranges(ctrl, 'chain_ratio', 'occ240'),
        relined_chain_ratio_real=ranges(rel, 'chain_ratio'),
        relined_head_overlap_real=ranges(rel, 'head.head_overlap'),
        zl=dict(head=ctrl['voynich']['full']['head'],
                chain_ratio=ctrl['voynich']['full']['chain_ratio'],
                share_mean=ctrl['voynich']['full']['structure']['share_mean'],
                modal=ctrl['voynich']['full']['structure']['modal'],
                n=ctrl['voynich']['full']['structure']['n'],
                page_ratio=ctrl['voynich']['full']['locality']['page_ratio'],
                quire_ratio=ctrl['voynich']['full']['locality']['quire_ratio'],
                top110_head_overlap=ctrl['voynich']['top110']['head']['head_overlap'],
                top110_chain_ratio=ctrl['voynich']['top110']['chain_ratio'],
                occ240_chain_ratio=ctrl['voynich']['occ240']['chain_ratio']),
        it2a_overlap=dict(words=it['words_overlap'],
                          share_it=it['words_overlap_share_of_it'],
                          share_zl=it['words_overlap_share_of_zl'],
                          types=it['types_overlap'],
                          types_share_it=it['types_overlap_share_of_it']),
        decomp=dict(zl_overlap_share=dec['zl_overlap_share'],
                    zl_overlap=dec['zl_overlap']))
    dump('e08_withdraw.json', out)
    print(json.dumps({k: v for k, v in out.items() if not isinstance(v, dict)},
                     indent=1))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'anatomy'
    fn = {'anatomy': anatomy, 'control': control, 'closed': closed,
          'position': position, 'it2a': it2a, 'iid': iid, 'decomp': decomp,
          'withdraw': withdraw, 'topk': topk,
          'relined': lambda: control(relined=True, name='e02_relined.json',
                                     table='t03_relined.csv')}[cmd]
    fn()
