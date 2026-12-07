# Exclusion-map PNG per star: fraction of random orientations excluded (all tests combined), dark companion, M1 = 0.9 Msun.
import json, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
d = json.load(open(sys.argv[1])); out = sys.argv[2]
cols = ['#ffffff', '#cce3fd', '#84b9f3', '#338ced', '#1757ac']   # sequential blue ramp (light = little excluded)
levels = [0, 0.5, 0.9, 0.99, 0.999, 1.0001]
names = {'T': 'TYC 1463-557-1', 'S1': 'S1 (Gaia DR3 817780125554614912)', 'S2': 'S2 (Gaia DR3 369906845803082880)',
         'S3': 'S3 (Gaia DR3 4991372058087030144)', 'S4': 'S4 (Gaia DR3 5040370900425205760)'}
for s, r in d.items():
    P = np.array(r['periods_d']) / 365.25; M = np.array(r['masses']); F = np.array(r['frac']['all'])
    fig, ax = plt.subplots(figsize=(7.2, 4.6), dpi=130)
    cs = ax.contourf(P, M, F, levels=levels, colors=cols[:5])
    ln = ax.contour(P, M, F, levels=[0.5, 0.9], colors=['#5a5a5a', '#1a1a1a'], linewidths=[1.0, 1.6])
    ax.set_xscale('log'); ax.set_yscale('log')
    bb = dict(boxstyle='round,pad=0.15', fc='white', ec='none', alpha=0.85)
    for m, lab, f in ((0.6, '0.6 Msun (typical white dwarf)', 1.05), (1.4, '1.4 Msun (neutron star)', 0.86)):
        ax.axhline(m, color='#9a9a9a', lw=1.1, ls='--'); ax.text(P[0] * 1.3, m * f, lab, fontsize=8, color='#222222', va='bottom' if f > 1 else 'top', bbox=bb)
    ax.axvline(5.5, color='#ffffff', lw=0.9, ls=':'); ax.text(5.5 * 1.08, 0.058, 'Gaia DR4 span (5.5 yr)', fontsize=7, color='#222222', rotation=90, va='bottom', bbox=bb)
    from matplotlib.lines import Line2D
    ax.legend([Line2D([], [], color='#5a5a5a', lw=1.0), Line2D([], [], color='#1a1a1a', lw=1.6)], ['50% of orientations excluded', '90% of orientations excluded'],
              loc='lower right', fontsize=7, frameon=True, framealpha=0.9)
    ax.set_xlabel('orbital period (years)'); ax.set_ylabel('companion mass (solar masses)')
    ax.set_title(f"{names[s]}: dark companions excluded\n(fraction of random orientations; astrometry + RV; primary {r['M1']} Msun)", fontsize=9.5)
    ax.set_xlim(P[0], P[-1]); ax.set_ylim(M[0], M[-1])
    from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator
    ax.yaxis.set_major_locator(FixedLocator([0.05, 0.1, 0.2, 0.5, 1.0])); ax.yaxis.set_major_formatter(FixedFormatter(['0.05', '0.1', '0.2', '0.5', '1']))
    ax.yaxis.set_minor_locator(NullLocator())
    xt = [0.01, 0.1, 1, 10, 100, 1000]; ax.xaxis.set_major_locator(FixedLocator(xt)); ax.xaxis.set_major_formatter(FixedFormatter(['0.01', '0.1', '1', '10', '100', '1000']))
    sec = ax.secondary_xaxis('top', functions=(lambda y: y * 365.25, lambda dd: dd / 365.25)); sec.set_xlabel('days', fontsize=8); sec.tick_params(labelsize=7); sec.xaxis.set_major_locator(FixedLocator([1, 10, 100, 1e3, 1e4, 1e5])); sec.xaxis.set_major_formatter(FixedFormatter(['1', '10', '100', '1,000', '10,000', '100,000']))
    cb = fig.colorbar(cs, ax=ax, ticks=[0.25, 0.7, 0.945, 0.9945, 0.9995]); cb.ax.set_yticklabels(['<50%', '50-90%', '90-99%', '99-99.9%', '>99.9%'], fontsize=7)
    cb.set_label('orientations excluded', fontsize=8)
    for sp in ('top', 'right'): ax.spines[sp].set_visible(True)
    ax.grid(False); fig.tight_layout(); fig.savefig(f'{out}/exclusion_map_{s}.png'); plt.close(fig)
print('ok')
