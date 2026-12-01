import pandas as pd

bat = pd.read_csv('final_batting_rankings.csv').head(10)
print('=== TOP 10 BATTERS PROFILES ===')
for _, r in bat.iterrows():
    print(f"Rank {int(r['rank'])}: {r['striker_name']} (ID: {int(r['striker_id'])})")
    print(f"   HP Balls: {int(r['hp_balls'])}, Runs: {int(r['hp_runs'])}, Outs: {int(r['hp_outs'])}")
    print(f"   HP SR: {r['hp_sr']:.2f} (Delta SR: {r['delta_sr']:+.2f}), HP Avg: {r['hp_avg']:.2f}")
    print(f"   HP Dot%: {r['hp_dot_pct']:.1f}%, Boundary%: {r['hp_bnd_pct']:.1f}%")
    print(f"   HP Inns: {int(r['hp_inns_count'])}, Success Rate: {r['hp_success_rate']:.1f}%")
    print(f"   Composite Score (BPI): {r['bpi_100']:.2f}")
    print()

bowl = pd.read_csv('final_bowling_rankings.csv').head(10)
print('=== TOP 10 BOWLERS PROFILES ===')
for _, r in bowl.iterrows():
    print(f"Rank {int(r['rank'])}: {r['bowler_name']} (ID: {int(r['bowler_id'])})")
    print(f"   HP Balls: {int(r['hp_balls'])}, Runs: {int(r['hp_runs'])}, Wkts: {int(r['hp_wkts'])}")
    print(f"   HP Econ: {r['hp_econ']:.2f} (Delta Econ: {r['delta_econ']:+.2f}), HP SR: {r['hp_sr']:.2f}")
    print(f"   HP Dot%: {r['hp_dot_pct']:.1f}%, Boundary%: {r['hp_bnd_pct']:.1f}%")
    print(f"   HP Overs: {int(r['hp_overs_count'])}, Success Rate: {r['hp_over_success_rate']:.1f}%")
    print(f"   Composite Score (BwPI): {r['bwpi_100']:.2f}")
    print()
