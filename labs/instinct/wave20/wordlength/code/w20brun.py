#!/usr/bin/env python3
"""Wave 20 lane B: the two word-length items, run.

  python3 w20brun.py instrument   # e01, the instrument and wave 16's numbers
  python3 w20brun.py wider        # e02, the whole manuscript, sixteen quires
  python3 w20brun.py within       # e03, the within-quire design and its power
  python3 w20brun.py ratio        # e04, the length-position ratio
  python3 w20brun.py verdict      # e05, the two verdicts, assembled
"""
import collections
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w20blib as B                                                      # noqa: E402

L = B.L


def r(x, k=4):
    return None if x is None else round(float(x), k)


def short(d, keys):
    return {k: r(d.get(k)) for k in keys if k in d}


# ---------------------------------------------------------------------------
# e01  the instrument, and wave 16's numbers reproduced
# ---------------------------------------------------------------------------

def exp_instrument():
    out = dict(corpora={}, quires={}, pages={})
    for which in ('ZL', 'IT'):
        c = B.page_corpus(which, 'B')
        pt = B.series_table(c)
        order = c['pages']
        v = B.vals(pt, order, 'cpw')
        sec = B.B16.block_labels(c, 'section')
        qui = B.B16.block_labels(c, 'quire')
        han = B.B16.block_labels(c, 'hand')
        rec = dict(pages=len(order), lines=len(c['lines']),
                   tokens=sum(len(Ln) for Ln in c['lines']),
                   types=len(set(w for Ln in c['lines'] for w in Ln)),
                   layout_section=B.B16.layout(c, 'section'),
                   layout_quire=B.B16.layout(c, 'quire'),
                   layout_hand=B.B16.layout(c, 'hand'),
                   var_share_section=B.B16.var_share(v, sec),
                   var_share_quire=B.B16.var_share(v, qui),
                   var_share_hand=B.B16.var_share(v, han),
                   expected_share_quire=B.expected_share(len(set(qui)), len(v)),
                   expected_share_section=B.expected_share(len(set(sec)), len(v)),
                   split_half=B.split_half(c),
                   quire_F=B.quire_f(v, qui),
                   section_F=B.quire_f(v, sec),
                   nested_quire_in_section=B.nested_share(v, sec, qui),
                   mean_cpw=statistics.mean(v), sd_cpw=statistics.pstdev(v))
        # wave 16's three nulls on the same series
        rec['nulls'] = {}
        for name, blk in (('global', None), ('section', sec), ('quire', qui)):
            rec['nulls'][name] = short(B.whole_series(v, blk, reps=4000),
                                       ('r', 'null_mean', 'null_sd', 'z', 'p'))
        for key in ('gpw', 'chars', 'words', 'lines', 'ttr', 'hapax', 'pfin', 'lfm'):
            rec['nulls'][key + '_quire'] = short(
                B.whole_series(B.vals(pt, order, key), qui, reps=2000),
                ('r', 'null_mean', 'null_sd', 'z', 'p'))
        out['corpora'][which] = rec

        # the per-quire table
        g = collections.defaultdict(list)
        for i, q in enumerate(qui):
            g[q].append(i)
        rows = []
        for q in sorted(g):
            ii = g[q]
            rows.append(dict(
                quire=q,
                sections=dict(collections.Counter(sec[i] for i in ii)),
                registers=dict(collections.Counter(c['register'][i] for i in ii)),
                pages=len(ii),
                lines=sum(pt[order[i]]['lines'] for i in ii),
                tokens=sum(pt[order[i]]['nwords'] for i in ii),
                mean_cpw=statistics.mean(v[i] for i in ii),
                sd_cpw=statistics.pstdev([v[i] for i in ii]) if len(ii) > 1 else None))
        out['quires'][which] = rows
        print(which, 'pages', rec['pages'], 'quires', len(set(qui)),
              'cpw', r(rec['mean_cpw']),
              'section null', r(rec['nulls']['section']['null_mean']),
              'quire null', r(rec['nulls']['quire']['null_mean']),
              'z', r(rec['nulls']['quire']['z']))
    B.save('e01_instrument', out)
    B.csv('t01_quires', ['corpus', 'quire', 'sections', 'registers', 'pages',
                         'lines', 'tokens', 'mean_cpw', 'sd_cpw'],
          [[w, q['quire'], '/'.join(sorted(q['sections'])),
            '/'.join(sorted(str(k) for k in q['registers'])),
            q['pages'], q['lines'], q['tokens'], r(q['mean_cpw'], 5),
            r(q['sd_cpw'], 5)] for w in out['quires'] for q in out['quires'][w]])
    return out


# ---------------------------------------------------------------------------
# e02  the wider set of gatherings
# ---------------------------------------------------------------------------

def exp_wider():
    out = {}
    for which in ('ZL', 'IT'):
        c = B.page_corpus(which, None)
        pt = B.series_table(c)
        order = c['pages']
        v = B.vals(pt, order, 'cpw')
        sec = B.B16.block_labels(c, 'section')
        qui = B.B16.block_labels(c, 'quire')
        han = B.B16.block_labels(c, 'hand')
        reg = c['register']
        cell_qs = B.cells(c, ('quire', 'section'))
        cell_qsr = B.cells(c, ('quire', 'section', 'register'))
        cell_qsh = B.cells(c, ('quire', 'section', 'hand'))
        rec = dict(pages=len(order), quires=len(set(qui)),
                   sections=len(set(sec)), registers=dict(collections.Counter(reg)),
                   same_quire_pairs=sum(1 for i in range(len(v) - 1) if qui[i] == qui[i + 1]),
                   same_qs_pairs=sum(1 for i in range(len(v) - 1) if cell_qs[i] == cell_qs[i + 1]),
                   same_qsr_pairs=sum(1 for i in range(len(v) - 1) if cell_qsr[i] == cell_qsr[i + 1]),
                   var_share_quire=B.B16.var_share(v, qui),
                   var_share_section=B.B16.var_share(v, sec),
                   expected_share_quire=B.expected_share(len(set(qui)), len(v)),
                   whole={}, same={})
        for name, blk in (('global', None), ('section', sec), ('quire', qui)):
            rec['whole'][name] = short(B.whole_series(v, blk, reps=3000),
                                       ('r', 'null_mean', 'null_sd', 'z', 'p'))
        for name, cell in (('q,s', cell_qs), ('q,s,reg', cell_qsr), ('q,s,hand', cell_qsh)):
            rec['same'][name + '_raw'] = short(B.perm_cell(v, cell, B.same_cell, reps=3000),
                                               ('observed', 'n', 'null_mean', 'null_sd', 'z', 'p'))
            rec['same'][name + '_centred'] = short(
                B.perm_cell(v, cell, B.same_cell_centred, reps=3000),
                ('observed', 'n', 'null_mean', 'null_sd', 'z', 'p'))
        # labelled pages only: the eleven unlabelled astronomical and
        # cosmological pages are the ones a register cell isolates
        keep = [i for i in range(len(v)) if reg[i] in ('A', 'B')]
        vv = [v[i] for i in keep]
        cc = [cell_qsr[i] for i in keep]
        rec['labelled'] = short(B.perm_cell(vv, cc, B.same_cell_centred, reps=3000),
                                ('observed', 'n', 'null_mean', 'null_sd', 'z', 'p'))
        # the same battery for the other page measures, on the labelled corpus
        rec['battery'] = {}
        for key in ('cpw', 'gpw', 'chars', 'words', 'ttr', 'hapax', 'pfin', 'lfm'):
            rec['battery'][key] = short(
                B.perm_cell(B.vals(pt, order, key), cell_qsr, B.same_cell_centred, reps=1500),
                ('observed', 'n', 'null_mean', 'null_sd', 'z', 'p'))
        # per quire, on the within-cell design
        g = collections.defaultdict(list)
        for i, q in enumerate(qui):
            g[q].append(i)
        rec['per_quire'] = {}
        for q in sorted(g):
            keep = set(g[q])
            rec['per_quire'][q] = short(
                dict(B.same_cell_centred([v[i] for i in sorted(keep)],
                                         [cell_qsr[i] for i in sorted(keep)])),
                ('r', 'n'))
        # jackknife: drop each quire in turn
        rec['jackknife'] = {}
        for q in sorted(g):
            keep = [i for i in range(len(v)) if qui[i] != q]
            rec['jackknife'][q] = short(
                B.perm_cell([v[i] for i in keep], [cell_qsr[i] for i in keep],
                            B.same_cell_centred, reps=800, seed=19),
                ('observed', 'n', 'null_mean', 'z', 'p'))
        out[which] = rec
        print(which, 'pages', rec['pages'], 'quires', rec['quires'],
              'whole quire', r(rec['whole']['quire']['z']),
              'same q,s,reg centred', r(rec['same']['q,s,reg_centred']['z']),
              'labelled', r(rec['labelled']['z']))
    B.save('e02_wider', out)
    return out


# ---------------------------------------------------------------------------
# e03  the within-quire design on wave 16's own corpus, and its power
# ---------------------------------------------------------------------------

def exp_within():
    out = {}
    for which in ('ZL', 'IT'):
        c = B.page_corpus(which, 'B')
        pt = B.series_table(c)
        order = c['pages']
        v = B.vals(pt, order, 'cpw')
        qui = B.B16.block_labels(c, 'quire')
        sec = B.B16.block_labels(c, 'section')
        han = B.B16.block_labels(c, 'hand')
        cell = B.cells(c, ('quire', 'section', 'register'))
        rec = dict(pairs=sum(1 for i in range(len(v) - 1) if cell[i] == cell[i + 1]),
                   cells=len(set(cell)),
                   same=short(B.perm_cell(v, cell, B.same_cell, reps=4000),
                              ('observed', 'n', 'null_mean', 'null_sd', 'z', 'p')),
                   centred=short(B.perm_cell(v, cell, B.same_cell_centred, reps=4000),
                                 ('observed', 'n', 'null_mean', 'null_sd', 'z', 'p')),
                   hand_cells=short(B.perm_cell(v, B.cells(c, ('quire', 'section', 'hand')),
                                                B.same_cell_centred, reps=2000),
                                    ('observed', 'n', 'null_mean', 'z', 'p')),
                   per_quire={}, jackknife={})
        g = collections.defaultdict(list)
        for i, q in enumerate(qui):
            g[q].append(i)
        for q in sorted(g):
            ii = sorted(g[q])
            sub = dict(B.same_cell_centred([v[i] for i in ii], [cell[i] for i in ii]))
            sub.update(B.perm_cell([v[i] for i in ii], [cell[i] for i in ii],
                                   B.same_cell_centred, reps=2000, seed=23)
                       if sub['n'] >= 4 else {})
            rec['per_quire'][q] = short(sub, ('r', 'n', 'null_mean', 'z', 'p'))
            keep = [i for i in range(len(v)) if qui[i] != q]
            rec['jackknife'][q] = short(
                B.perm_cell([v[i] for i in keep], [cell[i] for i in keep],
                            B.same_cell_centred, reps=2000, seed=29),
                ('observed', 'n', 'null_mean', 'z', 'p'))
        out[which] = rec
        print(which, 'same-cell z', r(rec['centred']['z']),
              'p', r(rec['centred']['p'], 4), 'n', rec['centred']['n'],
              'no M z', r(rec['jackknife'].get('M', {}).get('z')))

    # power, on the B corpus and on the whole manuscript
    pw = {}
    for name, which, lang, kinds in (('B_9quires', 'ZL', 'B', ('quire', 'section', 'register')),
                                     ('all_16quires', 'ZL', None, ('quire', 'section', 'register'))):
        c = B.page_corpus(which, lang)
        pt = B.series_table(c)
        v = B.vals(pt, c['pages'], 'cpw')
        cell = B.cells(c, kinds)
        pw[name] = B.power(v, cell, reps=300, null_reps=2000)
        print(name, [(x['rho'], r(x['detect'], 2)) for x in pw[name]['rows']])
    B.save('e03_within', dict(designs=out, power=pw))
    B.csv('t03_power', ['design', 'rho', 'detect', 'mean_r', 'crit', 'null_mean'],
          [[k, x['rho'], r(x['detect'], 3), r(x['mean_r'], 3), r(x['crit'], 3),
            r(x['null_mean'], 3)] for k in pw for x in pw[k]['rows']])
    B.csv('t02_perquire', ['corpus', 'quire', 'pairs', 'r', 'null', 'z', 'p'],
          [[w, q, d['n'], r(d.get('r'), 3), r(d.get('null_mean'), 3),
            r(d.get('z'), 2), r(d.get('p'), 3)]
           for w in out for q, d in out[w]['per_quire'].items()])
    return out


# ---------------------------------------------------------------------------
# e04  the length-position ratio
# ---------------------------------------------------------------------------

ARMS = ('S2', 'S4', 'F1', 'F2', 'F3', 'F2_heldout', 'F2_cross')


def arms_from_files():
    """Every arm's recorded length-position ratio, read from the data file that
    holds it, so the 1.234 against 1.20 question is answered by the files and
    not by either lane's prose."""
    out = {}
    e01 = json.load(open(os.path.join(B.LAB, 'wave12/joint/data/e01_instrument.json')))
    out['real'] = dict(source='wave12/joint/data/e01_instrument.json',
                       len_pos=e01['real']['len_pos_ratio'])
    for a in ('S2', 'S4'):
        d = json.load(open(os.path.join(B.LAB, 'wave12/joint/data/e02_%s.json' % a)))
        out[a] = dict(source='wave12/joint/data/e02_%s.json' % a,
                      len_pos=d['mean']['len_pos_ratio'])
    g = json.load(open(os.path.join(B.LAB, 'wave14/boundary/data/e03_generate.json')))
    for a in ('S4', 'F1', 'F2', 'F3', 'F2_heldout', 'F2_cross'):
        if a in g['models']:
            out[a + '_w14'] = dict(source='wave14/boundary/data/e03_generate.json',
                                   len_pos=g['models'][a]['mean']['len_pos_ratio'])
    o = json.load(open(os.path.join(B.LAB, 'wave14/boundary/data/e07_open.json')))
    for it in o['items']:
        if it['item'].startswith('the length-position'):
            out['e07_open_real'] = dict(source='wave14/boundary/data/e07_open.json',
                                        len_pos=it['real']['len_pos'])
            out['e07_open_best'] = dict(source='wave14/boundary/data/e07_open.json',
                                        len_pos=it['best']['len_pos'], arm=it['best']['name'])
    return out


def exp_ratio():
    out = dict(arms=arms_from_files(), real={}, generated={})
    # the arithmetic of the prefix, with no model behind it
    for which in ('ZL', 'IT'):
        c = L.corpus(which)
        lines = c['lines']
        out['real'][which] = dict(
            tokens=sum(len(Ln) for Ln in lines), lines=len(lines),
            len_pos=B.len_pos(lines),
            positions=B.lengths_by_position(lines),
            prepend_noninitial=B.len_pos(B.prepend_one(lines)),
            prepend_all=B.len_pos(B.prepend_all(lines)))
        print(which, 'real', r(out['real'][which]['len_pos']['ratio']),
              'prepend', r(out['real'][which]['prepend_noninitial']['ratio']))

    reps = {'ZL': 4, 'IT': 3}
    for which in ('ZL', 'IT'):
        c = L.corpus(which)
        md, tabs = B.fit_all(c)
        tab = tabs[2]
        arms = {}
        for arm in ('S2', 'F2', 'F2_sub', 'O2'):
            rows = []
            for k in range(reps[which]):
                rng = B.random.Random(7 + 1000 * k)
                if arm == 'S2':
                    gl, po = B.gen_s2(c, md, rng)
                elif arm == 'F2':
                    gl, po = B.gen_prefix(c, md, tab, rng)
                elif arm == 'F2_sub':
                    gl, po = B.gen_sub(c, md, tab, rng)
                else:
                    gl, po = B.gen_oracle(c, md, tab, rng)
                lp = B.len_pos(gl)
                sc = B.M.score(gl)
                rows.append(dict(len_pos=lp['ratio'], short=lp['short'],
                                 long=lp['long'], mi1=sc['mi_k']['1'],
                                 mi2=sc['mi_k']['2'], types=sc['types'],
                                 char_cv=sc['char_cv'], lf_m=sc['lf_m'],
                                 positions=B.lengths_by_position(gl)))
            agg = {k: statistics.mean([x[k] for x in rows])
                   for k in ('len_pos', 'short', 'long', 'mi1', 'mi2', 'types',
                             'char_cv', 'lf_m')}
            agg['len_pos_sd'] = statistics.pstdev([x['len_pos'] for x in rows])
            agg['positions'] = {k: statistics.mean([x['positions'][k] for x in rows])
                                for k in ('fin', 'ini', 'int')}
            agg['reps'] = reps[which]
            arms[arm] = agg
            print(which, arm, 'len_pos', r(agg['len_pos'], 3),
                  '+-', r(agg['len_pos_sd'], 3), 'MI1', r(agg['mi1'], 3),
                  'fin', r(agg['positions']['fin'], 2),
                  'ini', r(agg['positions']['ini'], 2))
        out['generated'][which] = arms
    B.save('e04_ratio', out)
    B.csv('t04_arms', ['source', 'arm', 'len_pos'],
          [[v['source'], k, r(v['len_pos'], 4)] for k, v in out['arms'].items()])
    B.csv('t05_impose', ['corpus', 'arm', 'len_pos', 'len_pos_sd', 'mi1', 'types',
                         'mean_fin', 'mean_ini', 'mean_int'],
          [[w, a, r(d['len_pos'], 4), r(d['len_pos_sd'], 4), r(d['mi1'], 4),
            round(d['types']), r(d['positions']['fin'], 3), r(d['positions']['ini'], 3),
            r(d['positions']['int'], 3)]
           for w in out['generated'] for a, d in out['generated'][w].items()])
    return out


# ---------------------------------------------------------------------------
# e05  the verdicts, assembled from the files this lane wrote
# ---------------------------------------------------------------------------

def exp_verdict():
    e01 = json.load(open(os.path.join(B.DATA, 'e01_instrument.json')))
    e02 = json.load(open(os.path.join(B.DATA, 'e02_wider.json')))
    e03 = json.load(open(os.path.join(B.DATA, 'e03_within.json')))
    e04 = json.load(open(os.path.join(B.DATA, 'e04_ratio.json')))
    out = dict(item1={}, item2={})
    zl = e01['corpora']['ZL']
    it = e01['corpora']['IT']
    out['item1'] = dict(
        wave16_reproduced=dict(
            ZL=dict(r=zl['nulls']['global']['r'], section=zl['nulls']['section']['null_mean'],
                    section_z=zl['nulls']['section']['z'], quire=zl['nulls']['quire']['null_mean'],
                    quire_z=zl['nulls']['quire']['z'], quire_p=zl['nulls']['quire']['p']),
            IT=dict(r=it['nulls']['global']['r'], section=it['nulls']['section']['null_mean'],
                    section_z=it['nulls']['section']['z'], quire=it['nulls']['quire']['null_mean'],
                    quire_z=it['nulls']['quire']['z'], quire_p=it['nulls']['quire']['p'])),
        quires_differ=dict(
            ZL=dict(share=zl['var_share_quire']['share'], expected=zl['expected_share_quire'],
                    F=zl['quire_F']['F'], p=zl['quire_F']['p'],
                    nested_quire_in_section=zl['nested_quire_in_section']['share'],
                    split_half=zl['split_half']),
            IT=dict(share=it['var_share_quire']['share'], expected=it['expected_share_quire'],
                    F=it['quire_F']['F'], p=it['quire_F']['p'],
                    nested_quire_in_section=it['nested_quire_in_section']['share'],
                    split_half=it['split_half'])),
        within_quire=dict(
            ZL=e03['designs']['ZL']['centred'], IT=e03['designs']['IT']['centred'],
            ZL_no_M=e03['designs']['ZL']['jackknife']['M'],
            IT_no_M=e03['designs']['IT']['jackknife']['M'],
            ZL_M=e03['designs']['ZL']['per_quire']['M'],
            IT_M=e03['designs']['IT']['per_quire']['M']),
        wider=dict(
            ZL=dict(pages=e02['ZL']['pages'], quires=e02['ZL']['quires'],
                    whole=e02['ZL']['whole']['quire'], same=e02['ZL']['same']['q,s,reg_centred'],
                    labelled=e02['ZL']['labelled']),
            IT=dict(pages=e02['IT']['pages'], quires=e02['IT']['quires'],
                    whole=e02['IT']['whole']['quire'], same=e02['IT']['same']['q,s,reg_centred'],
                    labelled=e02['IT']['labelled'])),
        power={k: [(x['rho'], x['detect']) for x in v['rows']] for k, v in e03['power'].items()})
    out['item2'] = dict(
        arms={k: r(v['len_pos']) for k, v in e04['arms'].items()},
        real={w: dict(len_pos=r(e04['real'][w]['len_pos']['ratio']),
                      prepend=r(e04['real'][w]['prepend_noninitial']['ratio']))
              for w in e04['real']},
        generated={w: {a: dict(len_pos=r(d['len_pos'], 3), sd=r(d['len_pos_sd'], 3),
                               mi1=r(d['mi1'], 3), types=round(d['types']))
                       for a, d in e04['generated'][w].items()} for w in e04['generated']})
    B.save('e05_verdict', out)
    print(json.dumps(out['item2']['generated'], indent=1)[:800])
    return out


def main(argv):
    what = argv[1] if len(argv) > 1 else 'all'
    if what in ('all', 'instrument'):
        exp_instrument()
    if what in ('all', 'wider'):
        exp_wider()
    if what in ('all', 'within'):
        exp_within()
    if what in ('all', 'ratio'):
        exp_ratio()
    if what in ('all', 'verdict'):
        exp_verdict()


if __name__ == '__main__':
    main(sys.argv)
