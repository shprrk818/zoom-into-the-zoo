"""Sensitivity checks on the saved benchmark (docs/평가결과/baseline_games.csv).

    python3 sensitivity_check.py <baseline_games.csv> <output.csv>

1) strict20 : a win recorded with more than 20 questions is counted as a failure (all methods).
2) cluster  : bootstrap that resamples the 37 species (clusters) instead of single games.
game_ci_redraw is a fresh game-level bootstrap for comparison only; the reported game-level
intervals are the ones in baseline_tests.csv.
Nothing in the original results is changed or removed. numpy only, seed 0, 10,000 replicates.
"""
import csv
import sys

import numpy as np

B, SEED, CAP = 10000, 0, 20


def main(src, out):
    rows = list(csv.DictReader(open(src, encoding='utf-8')))
    res = []
    for noise in ('0.0', '0.1', '0.2'):
        sp = sorted({r['species'] for r in rows})
        W = {}
        for m in ('ours', 'B1', 'B2'):
            for cap in (False, True):
                a = {s: [] for s in sp}
                for r in rows:
                    if r['noise'] == noise and r['method'] == m:
                        a[r['species']].append(int(r['won'] == '1' and not (cap and int(r['questions']) > CAP)))
                W[m, cap] = np.array([a[s] for s in sp])          # 37 species x 20 games
        over = {m: [r for r in rows if r['noise'] == noise and r['method'] == m and int(r['questions']) > CAP]
                for m in ('ours', 'B1', 'B2')}
        for m in ('ours', 'B1', 'B2'):
            res.append(dict(noise=noise, item=m, n=W[m, False].size, wins=W[m, False].sum(),
                            success=round(W[m, False].mean() * 100, 2), games_over_20=len(over[m]),
                            wins_over_20=sum(r['won'] == '1' for r in over[m]),
                            wins_strict20=W[m, True].sum(), success_strict20=round(W[m, True].mean() * 100, 2)))
        for b in ('B1', 'B2'):
            for cap in (False, True):
                x, y = W['ours', cap], W[b, cap]
                rng = np.random.default_rng(SEED)
                g = [rng.integers(0, x.size, (B, x.size)) for _ in 'xy']
                game = x.ravel()[g[0]].mean(1) - y.ravel()[g[1]].mean(1)
                k = rng.integers(0, len(sp), (B, len(sp)))          # same species drawn for both methods
                clus = (x.mean(1) - y.mean(1))[k].mean(1)
                q = lambda v: '[%.2f, %.2f]' % tuple(np.percentile(v, [2.5, 97.5]) * 100)
                res.append(dict(noise=noise, item=f'ours-{b}' + (' strict20' if cap else ''), n=x.size,
                                delta_pp=round((x.mean() - y.mean()) * 100, 2), game_ci_redraw=q(game), species_cluster_ci=q(clus)))
    keys = ['noise', 'item', 'n', 'wins', 'success', 'games_over_20', 'wins_over_20', 'wins_strict20',
            'success_strict20', 'delta_pp', 'game_ci_redraw', 'species_cluster_ci']
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, keys)
        w.writeheader()
        w.writerows(res)
    for r in res:
        print({k: str(v) for k, v in r.items()})


if __name__ == '__main__':
    main(*sys.argv[1:3])
