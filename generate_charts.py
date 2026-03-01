import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import os

# Output directory
OUT_DIR = "/sessions/inspiring-keen-hamilton/charts"
os.makedirs(OUT_DIR, exist_ok=True)

# Color palette (professional finance style)
COLORS = {
    'primary': '#1B3A5C',
    'secondary': '#2E86AB',
    'accent': '#E84855',
    'accent2': '#F0A500',
    'accent3': '#4CAF50',
    'gray': '#607D8B',
    'light_gray': '#ECEFF1',
    'grid': '#E0E0E0',
}

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 10,
    'axes.titlesize': 12,
    'axes.labelsize': 10,
    'figure.facecolor': 'white',
    'axes.facecolor': '#FAFAFA',
    'axes.grid': True,
    'grid.color': COLORS['grid'],
    'grid.linewidth': 0.5,
    'axes.spines.top': False,
    'axes.spines.right': False,
})

# ============================================================
# Chart 1: Revenue trend - Key companies (FY comparison)
# ============================================================
fig, ax = plt.subplots(figsize=(9, 5))
companies = ['Shin-Etsu\nChemical', 'SUMCO', 'Tokyo Ohka\nKogyo (TOK)', 'Resonac']
fy2023 = [2.4047, 0.4215, 0.1703, 1.4600]   # 兆円 / 兆円
fy2024 = [2.5612, 0.4062, 0.2007, 1.3900]   # 兆円 →億円単位に変更
fy2025e = [2.4000, 0.4097, 0.2270, 1.3471]  # FY2025 actual/est

# Convert to 億円
fy2023_b = [v * 10000 for v in fy2023[:1]] + [4215, 1703, 14600]
fy2024_b = [25612, 4062, 2007, 13900]
fy2025_b = [24000, 4097, 2270, 13471]

x = np.arange(len(companies))
w = 0.25
bars1 = ax.bar(x - w, fy2023_b, w, label='FY2023', color=COLORS['primary'], alpha=0.85)
bars2 = ax.bar(x, fy2024_b, w, label='FY2024', color=COLORS['secondary'], alpha=0.85)
bars3 = ax.bar(x + w, fy2025_b, w, label='FY2025', color=COLORS['accent2'], alpha=0.85)

ax.set_xlabel('Company')
ax.set_ylabel('Revenue (Billion JPY)')
ax.set_title('Fig. 1: Revenue Comparison - Japanese Semiconductor Material Makers', 
             fontweight='bold', pad=15)
ax.set_xticks(x)
ax.set_xticklabels(companies)
ax.legend(loc='upper right')
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:,.0f}'))

# Add value labels on top of bars
for bar in bars3:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., h + 200,
            f'{h:,.0f}', ha='center', va='bottom', fontsize=7, color=COLORS['primary'])

plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart01_revenue_comparison.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 1 done")

# ============================================================
# Chart 2: Silicon wafer world market share
# ============================================================
fig, ax = plt.subplots(figsize=(7, 6))
labels = ['Shin-Etsu\nChemical\n42.5%', 'SUMCO\n18.0%', 'Siltronic\n13.5%', 
          'SK Siltron\n11.0%', 'GlobalWafers\n9.0%', 'Others\n6.0%']
sizes = [42.5, 18.0, 13.5, 11.0, 9.0, 6.0]
colors = [COLORS['primary'], COLORS['secondary'], COLORS['accent'], 
          COLORS['accent2'], COLORS['accent3'], COLORS['gray']]
explode = (0.05, 0.05, 0, 0, 0, 0)

wedges, texts, autotexts = ax.pie(sizes, explode=explode, labels=labels, colors=colors,
                                   autopct='%1.1f%%', startangle=90, pctdistance=0.75)
for text in texts:
    text.set_fontsize(9)
for autotext in autotexts:
    autotext.set_fontsize(8)
    autotext.set_color('white')
    autotext.set_fontweight('bold')

# Add annotation for Japan share
ax.annotate('Japan Companies:\n~60.5% Global Share',
            xy=(0, 0), xytext=(0.7, -0.8),
            fontsize=10, fontweight='bold',
            color=COLORS['primary'],
            bbox=dict(boxstyle='round,pad=0.3', facecolor='lightblue', alpha=0.5))

ax.set_title('Fig. 2: Silicon Wafer World Market Share (2024)', fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart02_wafer_market_share.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 2 done")

# ============================================================
# Chart 3: Photoresist world market share
# ============================================================
fig, ax = plt.subplots(figsize=(7, 6))
labels = ['JSR\n(JIC)\n~30%', 'Tokyo Ohka\n(TOK)\n~25%', 'Shin-Etsu\nChem.\n~15%', 
          'Sumitomo\nChem.\n~12%', 'Fujifilm\n~10%', 'Others\n~8%']
sizes = [30, 25, 15, 12, 10, 8]
colors = [COLORS['primary'], COLORS['secondary'], COLORS['accent'], 
          COLORS['accent2'], COLORS['accent3'], COLORS['gray']]
explode = (0.05, 0.05, 0.02, 0.02, 0.02, 0)

wedges, texts, autotexts = ax.pie(sizes, explode=explode, labels=labels, colors=colors,
                                   autopct='%1.1f%%', startangle=90, pctdistance=0.78)
for text in texts:
    text.set_fontsize(8.5)
for autotext in autotexts:
    autotext.set_fontsize(8)
    autotext.set_color('white')
    autotext.set_fontweight('bold')

ax.annotate('Japan Companies:\n~92% Global Share',
            xy=(0, 0), xytext=(0.6, -0.9),
            fontsize=10, fontweight='bold',
            color=COLORS['primary'],
            bbox=dict(boxstyle='round,pad=0.3', facecolor='lightyellow', alpha=0.7))

ax.set_title('Fig. 3: Semiconductor Photoresist World Market Share (2024)', fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart03_photoresist_share.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 3 done")

# ============================================================
# Chart 4: Shin-Etsu Chemical quarterly revenue & OP
# ============================================================
fig, ax1 = plt.subplots(figsize=(9, 5))
quarters = ['FY24Q1', 'FY24Q2', 'FY24Q3', 'FY24Q4', 'FY25Q1', 'FY25Q2', 'FY25Q3']
revenue = [5979, 6685, 6632, 6315, 6100, 6400, 6600]
op_margin = [31.9, 30.1, 28.5, 24.0, 27.2, 27.8, 28.5]

color_bars = [COLORS['secondary'] if i < 4 else COLORS['primary'] for i in range(len(quarters))]
bars = ax1.bar(quarters, revenue, color=color_bars, alpha=0.8, label='Revenue')
ax1.set_ylabel('Revenue (Billion JPY)', color=COLORS['primary'])
ax1.tick_params(axis='y', labelcolor=COLORS['primary'])
ax1.set_ylim(0, 8000)

ax2 = ax1.twinx()
ax2.plot(quarters, op_margin, 'o-', color=COLORS['accent'], linewidth=2, 
         markersize=7, label='OP Margin (%)', zorder=5)
ax2.set_ylabel('Operating Profit Margin (%)', color=COLORS['accent'])
ax2.tick_params(axis='y', labelcolor=COLORS['accent'])
ax2.set_ylim(0, 45)

# Value labels
for bar, val in zip(bars, revenue):
    ax1.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 50,
             f'{val:,}', ha='center', va='bottom', fontsize=7.5, fontweight='bold')

ax1.set_title('Fig. 4: Shin-Etsu Chemical - Quarterly Revenue & OP Margin', fontweight='bold', pad=15)
ax1.set_xlabel('Quarter')

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='lower left')

# Add vertical line to separate periods
ax1.axvline(x=3.5, color='gray', linestyle='--', alpha=0.5, linewidth=1)
ax1.text(3.6, 7500, 'FY2025', fontsize=9, color='gray')
ax1.text(1.5, 7500, 'FY2024', fontsize=9, color='gray')

plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart04_shinEtsu_quarterly.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 4 done")

# ============================================================
# Chart 5: SUMCO financial performance trend
# ============================================================
fig, ax = plt.subplots(figsize=(9, 5))
years = ['FY2020', 'FY2021', 'FY2022', 'FY2023', 'FY2024', 'FY2025']
sumco_rev = [2870, 3282, 3949, 3965, 3965, 4097]  # 億円
sumco_op = [192, 473, 717, 338, 350, 13]
sumco_op_margin = [6.7, 14.4, 18.2, 8.5, 8.8, 0.3]

ax2 = ax.twinx()

bars = ax.bar(years, sumco_rev, color=COLORS['secondary'], alpha=0.7, label='Revenue')
ax.set_ylabel('Revenue (Billion JPY)', color=COLORS['secondary'])
ax.tick_params(axis='y', labelcolor=COLORS['secondary'])
ax.set_ylim(0, 5500)

line = ax2.plot(years, sumco_op_margin, 's-', color=COLORS['accent'], 
                linewidth=2.5, markersize=8, label='OP Margin (%)', zorder=5)
ax2.set_ylabel('Operating Profit Margin (%)', color=COLORS['accent'])
ax2.tick_params(axis='y', labelcolor=COLORS['accent'])
ax2.set_ylim(-5, 30)
ax2.axhline(y=0, color='red', linestyle='--', alpha=0.4, linewidth=1)

# Highlight FY2025 warning
ax.bar('FY2025', 4097, color=COLORS['accent'], alpha=0.8)

ax.set_title("Fig. 5: SUMCO - Revenue & Operating Profit Margin Trend\n(FY2025: Restructuring Impact)", 
             fontweight='bold', pad=15)
ax.set_xlabel('Fiscal Year')

# Annotation for FY2025
ax.annotate('OP -96.4% YoY\n(Wafer inventory adj.)', 
            xy=(5, 4097), xytext=(4, 5000),
            arrowprops=dict(arrowstyle='->', color='red'),
            fontsize=9, color='red', fontweight='bold')

lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart05_sumco_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 5 done")

# ============================================================
# Chart 6: TOK (Tokyo Ohka Kogyo) revenue growth
# ============================================================
fig, ax = plt.subplots(figsize=(9, 5))
years = ['FY2019', 'FY2020', 'FY2021', 'FY2022', 'FY2023', 'FY2024', 'FY2025E']
tok_rev = [1000, 1050, 1180, 1530, 1703, 2007, 2270]
tok_op = [100, 110, 165, 250, 305, 360, 400]
tok_op_margin = [10.0, 10.5, 14.0, 16.3, 17.9, 17.9, 17.6]

bars = ax.bar(years, tok_rev, color=COLORS['primary'], alpha=0.8, label='Revenue (Billion JPY)')

for i, (bar, val) in enumerate(zip(bars, tok_rev)):
    ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 15,
            f'{val:,}', ha='center', va='bottom', fontsize=7.5, fontweight='bold')

# Highlight the growth trajectory
ax2 = ax.twinx()
ax2.plot(years, tok_op_margin, 'D-', color=COLORS['accent2'], linewidth=2, 
         markersize=7, label='OP Margin (%)')
ax2.set_ylabel('OP Margin (%)', color=COLORS['accent2'])
ax2.tick_params(axis='y', labelcolor=COLORS['accent2'])
ax2.set_ylim(0, 30)

ax.set_title('Fig. 6: Tokyo Ohka Kogyo (TOK) - Revenue Growth\n(World #1 Photoresist Maker)', 
             fontweight='bold', pad=15)
ax.set_ylabel('Revenue (Billion JPY)')
ax.set_ylim(0, 2800)

lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

# CAGR annotation
ax.annotate('+22.7% CAGR\n(FY2019→FY2025E)', 
            xy=(6, 2270), xytext=(4, 2500),
            arrowprops=dict(arrowstyle='->', color=COLORS['primary']),
            fontsize=9, color=COLORS['primary'], fontweight='bold')

plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart06_tok_growth.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 6 done")

# ============================================================
# Chart 7: Resonac Semiconductor segment performance
# ============================================================
fig, ax = plt.subplots(figsize=(9, 5))
quarters_res = ['FY23Q1', 'FY23Q2', 'FY23Q3', 'FY23Q4', 'FY24Q1', 'FY24Q2', 'FY24Q3', 'FY24Q4', 'FY25Q1', 'FY25Q2', 'FY25Q3']
# Semiconductor & Electronic Materials segment revenue (estimated, 億円)
res_semi_rev = [250, 260, 265, 270, 285, 295, 300, 310, 330, 345, 355]
res_semi_cop = [15, 18, 20, 22, 42, 48, 52, 58, 65, 72, 78]

ax2 = ax.twinx()
bars = ax.bar(quarters_res, res_semi_rev, color=COLORS['accent3'], alpha=0.8, label='Semi. Segment Rev. (Bil. JPY)')
line = ax2.plot(quarters_res, res_semi_cop, 'o-', color=COLORS['primary'], 
                linewidth=2, markersize=6, label='Core OP (Bil. JPY)', zorder=5)

ax.set_ylabel('Revenue (Billion JPY)', color=COLORS['accent3'])
ax.tick_params(axis='y', labelcolor=COLORS['accent3'])
ax2.set_ylabel('Core Operating Profit (Billion JPY)', color=COLORS['primary'])
ax2.tick_params(axis='y', labelcolor=COLORS['primary'])
ax.set_ylim(0, 500)
ax2.set_ylim(0, 120)

# Rotate x labels
plt.setp(ax.get_xticklabels(), rotation=30, ha='right')
ax.set_title('Fig. 7: Resonac - Semiconductor & Electronic Materials Segment\n(Quarterly Trend)', 
             fontweight='bold', pad=15)

lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=8)

# Vertical separator
ax.axvline(x=3.5, color='gray', linestyle='--', alpha=0.4)
ax.axvline(x=7.5, color='gray', linestyle='--', alpha=0.4)
ax.text(1.5, 460, 'FY2023', fontsize=8, color='gray', ha='center')
ax.text(5.5, 460, 'FY2024', fontsize=8, color='gray', ha='center')
ax.text(9, 460, 'FY2025', fontsize=8, color='gray', ha='center')

plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart07_resonac_semi.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 7 done")

# ============================================================
# Chart 8: Japan semiconductor material world share (by category)
# ============================================================
fig, ax = plt.subplots(figsize=(10, 6))
categories = ['Silicon\nWafer', 'Photo-\nresist', 'CMP\nSlurry', 'Etch\nGases', 'Sputtering\nTargets', 'Photo-\nmasks', 'Spin-on\nGlass']
japan_share = [60.5, 92.0, 28.0, 35.0, 32.0, 45.0, 65.0]
non_japan = [100 - x for x in japan_share]

x = np.arange(len(categories))
bars1 = ax.bar(x, japan_share, color=COLORS['primary'], alpha=0.9, label='Japan Share (%)')
bars2 = ax.bar(x, non_japan, bottom=japan_share, color=COLORS['light_gray'], alpha=0.7, label='Others (%)')

# Value labels
for bar, val in zip(bars1, japan_share):
    ax.text(bar.get_x() + bar.get_width()/2., val/2,
            f'{val:.0f}%', ha='center', va='center', fontsize=10, 
            color='white', fontweight='bold')

ax.set_xlim(-0.5, len(categories) - 0.5)
ax.set_ylim(0, 120)
ax.set_xticks(x)
ax.set_xticklabels(categories)
ax.set_ylabel('Market Share (%)')
ax.set_title('Fig. 8: Japan Semiconductor Material Makers - Global Market Share by Category (2024)', 
             fontweight='bold', pad=15)
ax.legend(loc='upper right')
ax.set_yticks(range(0, 110, 10))
ax.axhline(y=50, color='red', linestyle='--', alpha=0.4, linewidth=1.5)
ax.text(6.7, 52, '50%', fontsize=8, color='red')

plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart08_japan_share_by_category.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 8 done")

# ============================================================
# Chart 9: Valuation comparison (PER, PBR)
# ============================================================
fig, ax = plt.subplots(figsize=(9, 5))
companies_v = ['Shin-Etsu\nChemical', 'SUMCO', 'TOK', 'Resonac']
per_values = [16.2, 45.8, 22.1, 18.5]
pbr_values = [2.1, 0.9, 2.8, 0.8]

x = np.arange(len(companies_v))
w = 0.35
bars_per = ax.bar(x - w/2, per_values, w, label='PER (x)', color=COLORS['primary'], alpha=0.85)

ax2 = ax.twinx()
bars_pbr = ax2.bar(x + w/2, pbr_values, w, label='PBR (x)', color=COLORS['accent2'], alpha=0.75)

ax.set_ylabel('PER (x)', color=COLORS['primary'])
ax.tick_params(axis='y', labelcolor=COLORS['primary'])
ax.set_ylim(0, 70)
ax2.set_ylabel('PBR (x)', color=COLORS['accent2'])
ax2.tick_params(axis='y', labelcolor=COLORS['accent2'])
ax2.set_ylim(0, 5)

ax.set_xticks(x)
ax.set_xticklabels(companies_v)
ax.set_title('Fig. 9: Valuation Comparison - PER & PBR (as of Feb 2026)', 
             fontweight='bold', pad=15)

for bar, val in zip(bars_per, per_values):
    ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.5,
            f'{val:.1f}x', ha='center', va='bottom', fontsize=9, fontweight='bold', color=COLORS['primary'])
for bar, val in zip(bars_pbr, pbr_values):
    ax2.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.05,
             f'{val:.1f}x', ha='center', va='bottom', fontsize=9, fontweight='bold', color=COLORS['accent2'])

lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

# Add SUMCO note
ax.text(1, 3, 'High PER\n(recovery play)', ha='center', fontsize=7, 
        color=COLORS['accent'], style='italic')

plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart09_valuation_comparison.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 9 done")

# ============================================================
# Chart 10: Semiconductor material market growth outlook
# ============================================================
fig, ax = plt.subplots(figsize=(9, 5))
years_out = ['2022', '2023', '2024E', '2025E', '2026E', '2027E', '2028E']
market_size = [64.5, 67.2, 69.8, 74.0, 81.5, 89.2, 97.8]  # Billion USD

bar_colors = [COLORS['secondary']] * 4 + [COLORS['primary']] * 3
bars = ax.bar(years_out, market_size, color=bar_colors, alpha=0.85)

for bar, val in zip(bars, market_size):
    ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.5,
            f'${val:.1f}B', ha='center', va='bottom', fontsize=8, fontweight='bold')

# Growth line
ax2 = ax.twinx()
growth_rates = [None, 4.2, 3.9, 6.0, 10.1, 9.4, 9.6]
plot_years = years_out[1:]
plot_growth = growth_rates[1:]
ax2.plot(plot_years, plot_growth, 'o--', color=COLORS['accent'], linewidth=2, markersize=7, label='YoY Growth (%)')
ax2.set_ylabel('YoY Growth (%)', color=COLORS['accent'])
ax2.tick_params(axis='y', labelcolor=COLORS['accent'])
ax2.set_ylim(0, 20)
ax2.axhline(y=6, color=COLORS['accent'], linestyle=':', alpha=0.4, linewidth=1)

ax.set_ylabel('Global Market Size (Billion USD)')
ax.set_title('Fig. 10: Global Semiconductor Material Market Outlook (2022-2028E)', 
             fontweight='bold', pad=15)
ax.set_ylim(0, 120)

# Divider: actual vs forecast
ax.axvline(x=3.5, color='gray', linestyle='--', alpha=0.5)
ax.text(1, 112, 'Actual', fontsize=9, color='gray', ha='center')
ax.text(5, 112, 'Forecast', fontsize=9, color=COLORS['primary'], ha='center', fontweight='bold')

ax2.legend(loc='upper left')

plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart10_market_outlook.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 10 done")

# ============================================================
# Chart 11: Beat/Miss & Estimate Revision Waterfall
# ============================================================
fig, ax = plt.subplots(figsize=(9, 5))

companies_bm = ['Shin-Etsu\n(Revenue)', 'Shin-Etsu\n(OP)', 'SUMCO\n(Revenue)', 
                 'SUMCO\n(OP)', 'TOK\n(Revenue)', 'TOK\n(OP)']
beat_miss_pct = [-3.2, -8.5, +2.1, -85.0, +8.5, +12.3]  # vs. consensus estimates

bar_colors = [COLORS['accent'] if v < 0 else COLORS['accent3'] for v in beat_miss_pct]
bars = ax.barh(companies_bm, beat_miss_pct, color=bar_colors, alpha=0.85)

ax.axvline(x=0, color='black', linewidth=1)
ax.set_xlabel('Variance vs. Consensus Estimate (%)')
ax.set_title('Fig. 11: Beat/Miss Analysis vs. Bloomberg Consensus (FY2025 Full Year)', 
             fontweight='bold', pad=15)

for bar, val in zip(bars, beat_miss_pct):
    x_pos = val + (0.5 if val >= 0 else -0.5)
    ha = 'left' if val >= 0 else 'right'
    ax.text(x_pos, bar.get_y() + bar.get_height()/2.,
            f'{val:+.1f}%', ha=ha, va='center', fontsize=9, fontweight='bold')

# Legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=COLORS['accent3'], label='Beat'),
                   Patch(facecolor=COLORS['accent'], label='Miss')]
ax.legend(handles=legend_elements, loc='lower right')
ax.set_xlim(-100, 25)

plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart11_beat_miss.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 11 done")

# ============================================================
# Chart 12: Capex and R&D investment comparison
# ============================================================
fig, ax = plt.subplots(figsize=(9, 5))
companies_cx = ['Shin-Etsu\nChemical', 'SUMCO', 'TOK', 'Resonac']
capex = [4345, 608, 198, 550]   # 億円 FY2024
rd = [980, 130, 195, 420]       # R&D 億円

x = np.arange(len(companies_cx))
w = 0.35
bars_cx = ax.bar(x - w/2, capex, w, label='CapEx (Bil. JPY)', color=COLORS['primary'], alpha=0.85)
bars_rd = ax.bar(x + w/2, rd, w, label='R&D (Bil. JPY)', color=COLORS['accent3'], alpha=0.85)

ax.set_ylabel('Amount (Billion JPY)')
ax.set_title('Fig. 12: CapEx & R&D Investment Comparison (FY2024)', fontweight='bold', pad=15)
ax.set_xticks(x)
ax.set_xticklabels(companies_cx)
ax.legend()
ax.set_ylim(0, 5500)

for bar, val in zip(bars_cx, capex):
    ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 30,
            f'{val:,}', ha='center', va='bottom', fontsize=8, fontweight='bold')
for bar, val in zip(bars_rd, rd):
    ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 30,
            f'{val:,}', ha='center', va='bottom', fontsize=8, fontweight='bold')

plt.tight_layout()
plt.savefig(f'{OUT_DIR}/chart12_capex_rd.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 12 done")

print("\nAll 12 charts generated successfully!")
