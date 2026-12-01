import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_theme(style="whitegrid", font="DejaVu Sans")
plt.rcParams['figure.dpi'] = 300
plt.rcParams['font.size'] = 11

os.makedirs('figures', exist_ok=True)

# Load data
bbb = pd.read_feather('processed_bbb.feather')
bat_rank = pd.read_csv('final_batting_rankings.csv')
bowl_rank = pd.read_csv('final_bowling_rankings.csv')

# ----------------- FIGURE 1: MPI DISTRIBUTION -----------------
fig, ax = plt.subplots(figsize=(10, 5))
sns.histplot(bbb['mpi'], bins=50, kde=True, color='#1f77b4', edgecolor='black', alpha=0.6, ax=ax)
ax.axvline(4.5, color='#ff7f0e', linestyle='--', linewidth=2, label='Medium Pressure Threshold (4.5)')
ax.axvline(6.5, color='#d62728', linestyle='--', linewidth=2, label='High Pressure Threshold (6.5)')

ax.set_title('Distribution of Match Pressure Index (MPI) across 200,999 T20 Deliveries (2022–2026)', fontsize=13, weight='bold', pad=12)
ax.set_xlabel('Match Pressure Index (MPI) [0 - 10]', fontsize=11, weight='bold')
ax.set_ylabel('Number of Deliveries', fontsize=11, weight='bold')
ax.legend(frameon=True, facecolor='white', framealpha=0.9)

# Annotate zones
ax.text(2.2, ax.get_ylim()[1]*0.82, 'Low Pressure / Baseline\n(59.9% of deliveries)', ha='center', fontsize=10, bbox=dict(boxstyle='round,pad=0.5', facecolor='#e6f2ff', edgecolor='#1f77b4'))
ax.text(5.5, ax.get_ylim()[1]*0.82, 'Medium Pressure\n(19.8% of balls)', ha='center', fontsize=10, bbox=dict(boxstyle='round,pad=0.5', facecolor='#fff2e6', edgecolor='#ff7f0e'))
ax.text(8.2, ax.get_ylim()[1]*0.82, 'High Pressure Zone\n(20.3% of balls)', ha='center', fontsize=10, bbox=dict(boxstyle='round,pad=0.5', facecolor='#ffe6e6', edgecolor='#d62728'))

plt.tight_layout()
plt.savefig('figures/figure1_mpi_distribution.png')
plt.close()
print("Figure 1 saved.")

# ----------------- FIGURE 2: PRESSURE IMPACT ON CRICKET METRICS -----------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

tiers = ['Low', 'Medium', 'High']
tier_bat_avg = [27.63, 24.07, 19.55]
tier_bat_sr = [133.59, 130.76, 138.92]
tier_bowl_sr = [20.64, 18.34, 15.01]
tier_bowl_econ = [8.63, 8.49, 9.13]

x = np.arange(len(tiers))
width = 0.35

# Plot 1: Batting
ax1.bar(x - width/2, tier_bat_avg, width, label='Batting Average (Runs/Wkt)', color='#2ca02c', edgecolor='black', alpha=0.85)
ax1_twin = ax1.twinx()
ax1_twin.bar(x + width/2, tier_bat_sr, width, label='Batting Strike Rate', color='#1f77b4', edgecolor='black', alpha=0.85)
ax1.set_xticks(x)
ax1.set_xticklabels(['Low Pressure', 'Medium Pressure', 'High Pressure'], weight='bold')
ax1.set_ylabel('Batting Average', color='#2ca02c', weight='bold')
ax1_twin.set_ylabel('Batting Strike Rate', color='#1f77b4', weight='bold')
ax1_twin.grid(False)
ax1.set_title('Batting Dynamics across Pressure Tiers\n(Avg drops 29%, SR surges)', weight='bold', fontsize=12)

# Plot 2: Bowling
ax2.bar(x - width/2, tier_bowl_econ, width, label='Economy Rate (rpo)', color='#d62728', edgecolor='black', alpha=0.85)
ax2_twin = ax2.twinx()
ax2_twin.bar(x + width/2, tier_bowl_sr, width, label='Bowling Strike Rate (Balls/Wkt)', color='#9467bd', edgecolor='black', alpha=0.85)
ax2.set_xticks(x)
ax2.set_xticklabels(['Low Pressure', 'Medium Pressure', 'High Pressure'], weight='bold')
ax2.set_ylabel('Economy Rate (Runs/Over)', color='#d62728', weight='bold')
ax2_twin.set_ylabel('Bowling Strike Rate (Balls/Wicket)', color='#9467bd', weight='bold')
ax2_twin.grid(False)
ax2.set_title('Bowling Dynamics across Pressure Tiers\n(Wickets fall 27% faster)', weight='bold', fontsize=12)

plt.tight_layout()
plt.savefig('figures/figure2_pressure_impact.png')
plt.close()
print("Figure 2 saved.")

# ----------------- FIGURE 3: TOP BATTERS SCATTER PLOT -----------------
fig, ax = plt.subplots(figsize=(11, 7))

top15_bat = bat_rank.head(15)
other_bat = bat_rank.iloc[15:]

scatter_other = ax.scatter(other_bat['hp_sr'], other_bat['hp_avg'], s=other_bat['hp_balls']/2.5, c='#cccccc', alpha=0.5, edgecolors='none', label='Other Eligible Batters')
scatter_top = ax.scatter(top15_bat['hp_sr'], top15_bat['hp_avg'], s=top15_bat['hp_balls']/2.0, c=top15_bat['delta_sr'], cmap='viridis', edgecolors='black', linewidth=1.5, zorder=5)

cbar = plt.colorbar(scatter_top, ax=ax)
cbar.set_label('Strike Rate Elevation under Pressure (Δ SR)', weight='bold')

for _, row in top15_bat.head(10).iterrows():
    ax.annotate(f"{int(row['rank'])}. {row['striker_name']}\n(SR {row['hp_sr']:.1f}, Avg {row['hp_avg']:.1f})",
                (row['hp_sr'], row['hp_avg']),
                xytext=(6, 6), textcoords='offset points', fontsize=9, weight='bold',
                bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8, edgecolor='gray'))

ax.axvline(138.92, color='red', linestyle=':', label='Population HP Strike Rate (138.9)')
ax.axhline(19.55, color='green', linestyle=':', label='Population HP Average (19.5)')

ax.set_title('Top 10 Pressure Batters: Strike Rate vs Batting Average in High Pressure\n(Bubble size proportional to HP Balls Faced)', weight='bold', fontsize=13, pad=12)
ax.set_xlabel('High-Pressure Strike Rate (Runs per 100 Balls)', weight='bold', fontsize=11)
ax.set_ylabel('High-Pressure Batting Average (Runs per Dismissal)', weight='bold', fontsize=11)
ax.legend(loc='lower right', frameon=True, facecolor='white')

plt.tight_layout()
plt.savefig('figures/figure3_top_batters.png')
plt.close()
print("Figure 3 saved.")

# ----------------- FIGURE 4: TOP BOWLERS SCATTER PLOT -----------------
fig, ax = plt.subplots(figsize=(11, 7))

top15_bowl = bowl_rank.head(15)
other_bowl = bowl_rank.iloc[15:]

ax.scatter(other_bowl['hp_econ'], other_bowl['hp_sr'], s=other_bowl['hp_balls']/2.5, c='#cccccc', alpha=0.5, edgecolors='none', label='Other Eligible Bowlers')
scatter_top_b = ax.scatter(top15_bowl['hp_econ'], top15_bowl['hp_sr'], s=top15_bowl['hp_wkts']*12.0, c=top15_bowl['delta_econ'], cmap='coolwarm', edgecolors='black', linewidth=1.5, zorder=5)

cbar_b = plt.colorbar(scatter_top_b, ax=ax)
cbar_b.set_label('Economy Tightening under Pressure (Δ Econ, + = Better)', weight='bold')

for _, row in top15_bowl.head(10).iterrows():
    ax.annotate(f"{int(row['rank'])}. {row['bowler_name']}\n(Econ {row['hp_econ']:.2f}, SR {row['hp_sr']:.1f})",
                (row['hp_econ'], row['hp_sr']),
                xytext=(6, 6), textcoords='offset points', fontsize=9, weight='bold',
                bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8, edgecolor='gray'))

ax.axvline(9.13, color='red', linestyle=':', label='Population HP Economy (9.13)')
ax.axhline(15.01, color='purple', linestyle=':', label='Population HP Strike Rate (15.01)')

ax.set_title('Top 10 Pressure Bowlers: Economy Rate vs Bowling Strike Rate in High Pressure\n(Bubble size proportional to HP Wickets, bottom-left is ideal)', weight='bold', fontsize=13, pad=12)
ax.set_xlabel('High-Pressure Economy Rate (Runs per Over)', weight='bold', fontsize=11)
ax.set_ylabel('High-Pressure Bowling Strike Rate (Balls per Wicket)', weight='bold', fontsize=11)
ax.invert_xaxis() # Lower economy is better (moving right)
ax.invert_yaxis() # Lower strike rate is better (moving up)
ax.legend(loc='lower left', frameon=True, facecolor='white')

plt.tight_layout()
plt.savefig('figures/figure4_top_bowlers.png')
plt.close()
print("Figure 4 saved.")

# ----------------- FIGURE 5: TOP 10 RANKINGS BAR CHART -----------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

top10_bat_plot = bat_rank.head(10).sort_values('rank', ascending=False)
colors_bat = sns.color_palette("mako", 10)
ax1.barh(top10_bat_plot['striker_name'], top10_bat_plot['bpi_100'], color=colors_bat, edgecolor='black')
ax1.set_xlabel('Batting Pressure Index Score (BPI)', weight='bold')
ax1.set_title('Top 10 Batters Under Pressure', weight='bold', fontsize=13)
for i, v in enumerate(top10_bat_plot['bpi_100']):
    ax1.text(v + 1, i, f"{v:.1f}", va='center', weight='bold', fontsize=10)
ax1.set_xlim(0, 115)

top10_bowl_plot = bowl_rank.head(10).sort_values('rank', ascending=False)
colors_bowl = sns.color_palette("rocket", 10)
ax2.barh(top10_bowl_plot['bowler_name'], top10_bowl_plot['bwpi_100'], color=colors_bowl, edgecolor='black')
ax2.set_xlabel('Bowling Pressure Index Score (BwPI)', weight='bold')
ax2.set_title('Top 10 Bowlers Under Pressure', weight='bold', fontsize=13)
for i, v in enumerate(top10_bowl_plot['bwpi_100']):
    ax2.text(v + 1, i, f"{v:.1f}", va='center', weight='bold', fontsize=10)
ax2.set_xlim(0, 115)

plt.tight_layout()
plt.savefig('figures/figure5_rankings_summary.png')
plt.close()
print("Figure 5 saved.")
