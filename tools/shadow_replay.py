"""Shadow baseline B2 (strict filter) replayed on the real kiosk games.

    python3 tools/shadow_replay.py <sessions_repaired.jsonl> <output folder>

Every valid answer given on the kiosk is applied to B2 in the same order. An animal that contradicts
one answer is removed ("I don't know" and confirmation rows are skipped, as in looplog.strict_b2).
B2 sees the questions our engine chose, so this is a replay and not a separate live run.

B2's result is reported as a range, because the replay cannot show which animal B2 would have named
when several candidates are left (the kiosk engine itself always makes a last guess at the limit):
  lower bound  B2 wins only if the true animal is the single candidate left
  upper bound  B2 wins whenever the true animal is still among the candidates

A second summary leaves out games in which every answer was the first button. They may be button checks
rather than real play.

Output: shadow_b2_games.csv (one row per completed game), shadow_b2_summary.csv,
        real_answers_sample_25rows.csv (recorded answers + B2 replay, for Appendix B)
"""
import csv
import json
import math
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)
from animal20q.data_loader import load            # noqa: E402
from animal20q.engine import Engine, UNKNOWN      # noqa: E402


def fits(E, a, gi):
    q = E.QI[a['q']]
    ts = E.tset(q, gi, a['shown'])
    return not (ts and len(ts) < E.k_of(q, a['shown']) and a['a'] not in ts)


def wilson(k, n, z=1.959964):
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / 2 / n) / d, z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / d
    return round(100 * (c - h), 1), round(100 * (c + h), 1)


def mcnemar(b, c):
    """Exact two-sided McNemar test on the discordant games."""
    n = b + c
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(max(b, c), n + 1)) / 2 ** n) if n else 1.0


def summary(label, res):
    n = len(res)
    won = sum(r['engine_won'] for r in res)
    summ = [dict(games=label, method='engine', wins=won, n=n, rate=round(100 * won / n, 1), wilson95=wilson(won, n),
                 engine_only='', b2_only='', mcnemar_p_two_sided='')]
    for k in ('b2_win_lower', 'b2_win_upper'):
        w = sum(r[k] for r in res)
        b = sum(r['engine_won'] and not r[k] for r in res)
        c = sum(r[k] and not r['engine_won'] for r in res)
        summ.append(dict(games=label, method=k, wins=w, n=n, rate=round(100 * w / n, 1), wilson95=wilson(w, n),
                         engine_only=b, b2_only=c, mcnemar_p_two_sided=round(mcnemar(b, c), 4)))
    return summ


def main(src, out):
    E = Engine(load(os.path.join(BASE, 'data', 'Animal_20Q_RaspberryPi_Data.xlsx')), learn_table={})
    names = [g.name for g in E.G]
    games = [json.loads(s) for s in open(src, encoding='utf-8') if s.strip()]
    res, sample = [], []
    for g in games:
        alive, n = set(range(len(names))), 0
        for a in g['answers']:
            if a['valid'] and not a['confirm'] and a['a'] != UNKNOWN:
                alive = {x for x in alive if fits(E, a, x)}
            n += 1
            if len(sample) < 25 and g['truth']:
                sample.append(dict(game=g['time'], answer_no=n, question_id=a['q'],
                                   answer='unknown' if a['a'] == UNKNOWN else a['a'], rt_s=a['rt'],
                                   re_ask=int(a['reask']), b2_alive=len(alive),
                                   b2_guess=names[min(alive)] if len(alive) == 1 else '',
                                   truth=g['truth'], outcome='won' if g['won'] else 'lost'))
        if not g['truth']:
            continue                                  # quit before the animal was known
        t = names.index(g['truth'])
        res.append(dict(game=g['time'], truth=g['truth'], engine_won=int(bool(g['won'])),
                        all_first_button=int(all(a['a'] == 0 for a in g['answers'])),
                        b2_candidates_left=len(alive), b2_true_animal_removed=int(t not in alive),
                        b2_win_lower=int(alive == {t}), b2_win_upper=int(t in alive)))
    os.makedirs(out, exist_ok=True)
    summ = summary('all completed games', res)
    summ += summary('without single-button games', [r for r in res if not r['all_first_button']])
    for name, rows in (('shadow_b2_games.csv', res), ('shadow_b2_summary.csv', summ),
                       ('real_answers_sample_25rows.csv', sample)):
        with open(os.path.join(out, name), 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, rows[0].keys())
            w.writeheader()
            w.writerows(rows)
    for s in summ:
        print(s)
    print('true animal removed by B2:', sum(r['b2_true_animal_removed'] for r in res),
          '| engine still won:', sum(r['b2_true_animal_removed'] and r['engine_won'] for r in res))


if __name__ == '__main__':
    main(*sys.argv[1:3])
