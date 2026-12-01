import pandas as pd
import numpy as np

# Load processed ball-by-ball
bbb = pd.read_feather('processed_bbb.feather')
path = r'6af458274c1e8_data_pack/Data Pack'
mapping = pd.read_csv(f'{path}/competition_team_player_mapping.csv')
player_map = mapping[['player_id', 'player_name']].drop_duplicates().set_index('player_id')['player_name'].to_dict()

# Flag dots and boundaries
bbb['is_batter_dot'] = (bbb['runs'] == 0) & bbb['is_legal']
bbb['is_batter_boundary'] = bbb['is_four'] | bbb['is_six']

# Baseline expected runs and wickets by overid and match_format
exp_stats = bbb.groupby(['match_format', 'overid']).agg(
    exp_runs=('runs', 'mean'),
    exp_bowler_runs=('bowler_runs', 'mean'),
    exp_wkts=('is_bowler_wicket', 'mean'),
    exp_outs=('is_wicket', 'mean')
).reset_index()

bbb = bbb.merge(exp_stats, on=['match_format', 'overid'], how='left')
bbb['bat_run_value'] = bbb['runs'] - bbb['exp_runs']
bbb['bowl_run_prevented'] = bbb['exp_bowler_runs'] - bbb['bowler_runs']
bbb['bowl_wkt_added'] = bbb['is_bowler_wicket'] - bbb['exp_wkts']
bbb['bowl_impact'] = bbb['bowl_run_prevented'] + bbb['bowl_wkt_added'] * 15.0

# ----------------- BATTER COMPOSITE RATING -----------------
bat_hp = bbb[bbb['is_high_pressure']].groupby(['striker_id', 'striker_name']).agg(
    hp_balls=('runs', 'count'),
    hp_runs=('runs', 'sum'),
    hp_outs=('is_wicket', 'sum'),
    hp_fours=('is_four', 'sum'),
    hp_sixes=('is_six', 'sum'),
    hp_dots=('is_batter_dot', 'sum'),
    hp_run_val=('bat_run_value', 'sum')
).reset_index()

bat_base = bbb[~bbb['is_high_pressure']].groupby(['striker_id', 'striker_name']).agg(
    base_balls=('runs', 'count'),
    base_runs=('runs', 'sum'),
    base_outs=('is_wicket', 'sum'),
    base_dots=('is_batter_dot', 'sum')
).reset_index()

bat = pd.merge(bat_hp, bat_base, on=['striker_id', 'striker_name'], how='left').fillna(0)

# Rates
bat['hp_sr'] = (bat['hp_runs'] / bat['hp_balls']) * 100.0
bat['hp_avg'] = bat['hp_runs'] / np.maximum(1, bat['hp_outs'])
bat['hp_bnd_pct'] = ((bat['hp_fours'] + bat['hp_sixes']) / bat['hp_balls']) * 100.0
bat['hp_dot_pct'] = (bat['hp_dots'] / bat['hp_balls']) * 100.0
bat['hp_val_per_100'] = (bat['hp_run_val'] / bat['hp_balls']) * 100.0

bat['base_sr'] = np.where(bat['base_balls'] > 0, (bat['base_runs'] / bat['base_balls']) * 100.0, 130.0)
bat['base_avg'] = np.where(bat['base_outs'] > 0, bat['base_runs'] / bat['base_outs'], 25.0)

bat['delta_sr'] = bat['hp_sr'] - bat['base_sr']
bat['avg_ratio'] = bat['hp_avg'] / np.maximum(10.0, bat['base_avg'])

# Consistency
hp_bat_inns = bbb[bbb['is_high_pressure']].groupby(['match_id', 'striker_id']).agg(
    inns_runs=('runs', 'sum'),
    inns_balls=('runs', 'count'),
    inns_outs=('is_wicket', 'sum')
).reset_index()
hp_bat_inns['inns_sr'] = (hp_bat_inns['inns_runs'] / hp_bat_inns['inns_balls']) * 100.0
hp_bat_inns['is_success'] = (hp_bat_inns['inns_balls'] >= 8) & ((hp_bat_inns['inns_sr'] >= 135.0) | (hp_bat_inns['inns_runs'] >= 20.0))

bat_consistency = hp_bat_inns.groupby('striker_id').agg(
    hp_inns_count=('match_id', 'count'),
    hp_success_count=('is_success', 'sum')
).reset_index()
bat_consistency['hp_success_rate'] = (bat_consistency['hp_success_count'] / bat_consistency['hp_inns_count']) * 100.0

bat = bat.merge(bat_consistency, on='striker_id', how='left').fillna(0)

# Sample size cutoff: minimum 150 balls in HP
bat_c = bat[bat['hp_balls'] >= 150].copy()

# Standardize z-scores
def zscore(s):
    return (s - s.mean()) / s.std()

# Batting Score:
# 1. Absolute Output (40%): z(hp_sr) * 0.25 + z(hp_avg) * 0.15
# 2. Value Added (20%): z(hp_val_per_100) * 0.20
# 3. Resilience / Elevation Delta (20%): z(delta_sr) * 0.15 + z(avg_ratio) * 0.05
# 4. Consistency (10%): z(hp_success_rate) * 0.10
# 5. Volume Reliability (10%): z(log(hp_balls)) * 0.10

bat_c['z_sr'] = zscore(bat_c['hp_sr'])
bat_c['z_avg'] = zscore(bat_c['hp_avg'].clip(upper=50)) # clip extreme outlier to avoid distortion
bat_c['z_val'] = zscore(bat_c['hp_val_per_100'])
bat_c['z_delta_sr'] = zscore(bat_c['delta_sr'])
bat_c['z_avg_ratio'] = zscore(bat_c['avg_ratio'].clip(upper=2.5))
bat_c['z_success'] = zscore(bat_c['hp_success_rate'])
bat_c['z_vol'] = zscore(np.log(bat_c['hp_balls']))

bat_c['bat_pressure_score'] = (
    0.25 * bat_c['z_sr'] +
    0.15 * bat_c['z_avg'] +
    0.20 * bat_c['z_val'] +
    0.15 * bat_c['z_delta_sr'] +
    0.05 * bat_c['z_avg_ratio'] +
    0.10 * bat_c['z_success'] +
    0.10 * bat_c['z_vol']
)

# Scale score to 0 - 100
b_min, b_max = bat_c['bat_pressure_score'].min(), bat_c['bat_pressure_score'].max()
bat_c['bpi_100'] = ((bat_c['bat_pressure_score'] - b_min) / (b_max - b_min)) * 100.0

bat_rank = bat_c.sort_values('bat_pressure_score', ascending=False).reset_index(drop=True)
bat_rank['rank'] = bat_rank.index + 1
bat_rank['mapped_name'] = bat_rank['striker_id'].map(player_map)

print("=== TOP 10 BATTERS UNDER PRESSURE ===")
top10_bat = bat_rank.head(10)[['rank', 'striker_id', 'striker_name', 'mapped_name', 'hp_balls', 'hp_runs', 'hp_outs', 'hp_sr', 'hp_avg', 'delta_sr', 'hp_success_rate', 'bpi_100']]
print(top10_bat.to_string())

# ----------------- BOWLER COMPOSITE RATING -----------------
bowl_hp = bbb[bbb['is_high_pressure']].groupby(['bowler_id', 'bowler_name']).agg(
    hp_balls=('is_legal', 'sum'),
    hp_runs=('bowler_runs', 'sum'),
    hp_wkts=('is_bowler_wicket', 'sum'),
    hp_fours=('is_four', 'sum'),
    hp_sixes=('is_six', 'sum'),
    hp_dots=('is_dot', 'sum'),
    hp_impact=('bowl_impact', 'sum')
).reset_index()

bowl_base = bbb[~bbb['is_high_pressure']].groupby(['bowler_id', 'bowler_name']).agg(
    base_balls=('is_legal', 'sum'),
    base_runs=('bowler_runs', 'sum'),
    base_wkts=('is_bowler_wicket', 'sum')
).reset_index()

bowl = pd.merge(bowl_hp, bowl_base, on=['bowler_id', 'bowler_name'], how='left').fillna(0)

bowl['hp_econ'] = (bowl['hp_runs'] / bowl['hp_balls']) * 6.0
bowl['hp_sr'] = bowl['hp_balls'] / np.maximum(1, bowl['hp_wkts'])
bowl['hp_avg'] = bowl['hp_runs'] / np.maximum(1, bowl['hp_wkts'])
bowl['hp_dot_pct'] = (bowl['hp_dots'] / bowl['hp_balls']) * 100.0
bowl['hp_bnd_pct'] = ((bowl['hp_fours'] + bowl['hp_sixes']) / bowl['hp_balls']) * 100.0
bowl['hp_impact_per_100'] = (bowl['hp_impact'] / bowl['hp_balls']) * 100.0

bowl['base_econ'] = np.where(bowl['base_balls'] > 0, (bowl['base_runs'] / bowl['base_balls']) * 6.0, 8.5)
bowl['base_sr'] = np.where(bowl['base_wkts'] > 0, bowl['base_balls'] / bowl['base_wkts'], 20.0)

bowl['delta_econ'] = bowl['base_econ'] - bowl['hp_econ']
bowl['delta_sr'] = bowl['base_sr'] - bowl['hp_sr']

# Consistency
hp_bowl_overs = bbb[bbb['is_high_pressure']].groupby(['match_id', 'overid', 'bowler_id']).agg(
    over_balls=('is_legal', 'sum'),
    over_runs=('bowler_runs', 'sum'),
    over_wkts=('is_bowler_wicket', 'sum')
).reset_index()
hp_bowl_overs['is_success'] = (hp_bowl_overs['over_runs'] <= 8) | (hp_bowl_overs['over_wkts'] >= 1)

bowl_consistency = hp_bowl_overs.groupby('bowler_id').agg(
    hp_overs_count=('overid', 'count'),
    hp_success_overs=('is_success', 'sum')
).reset_index()
bowl_consistency['hp_over_success_rate'] = (bowl_consistency['hp_success_overs'] / bowl_consistency['hp_overs_count']) * 100.0

bowl = bowl.merge(bowl_consistency, on='bowler_id', how='left').fillna(0)

bowl_c = bowl[bowl['hp_balls'] >= 150].copy()

# Bowler Score:
# 1. Absolute Output (40%): -z(hp_econ) * 0.25 + -z(hp_sr) * 0.15
# 2. Value Added (20%): z(hp_impact_per_100) * 0.20
# 3. Resilience / Elevation Delta (20%): z(delta_econ) * 0.15 + z(delta_sr) * 0.05
# 4. Consistency (10%): z(hp_over_success_rate) * 0.10
# 5. Volume Reliability (10%): z(log(hp_balls)) * 0.10

bowl_c['z_econ'] = -zscore(bowl_c['hp_econ'])
bowl_c['z_sr'] = -zscore(bowl_c['hp_sr'])
bowl_c['z_impact'] = zscore(bowl_c['hp_impact_per_100'])
bowl_c['z_delta_econ'] = zscore(bowl_c['delta_econ'])
bowl_c['z_delta_sr'] = zscore(bowl_c['delta_sr'])
bowl_c['z_success'] = zscore(bowl_c['hp_over_success_rate'])
bowl_c['z_vol'] = zscore(np.log(bowl_c['hp_balls']))

bowl_c['bowl_pressure_score'] = (
    0.25 * bowl_c['z_econ'] +
    0.15 * bowl_c['z_sr'] +
    0.20 * bowl_c['z_impact'] +
    0.15 * bowl_c['z_delta_econ'] +
    0.05 * bowl_c['z_delta_sr'] +
    0.10 * bowl_c['z_success'] +
    0.10 * bowl_c['z_vol']
)

bw_min, bw_max = bowl_c['bowl_pressure_score'].min(), bowl_c['bowl_pressure_score'].max()
bowl_c['bwpi_100'] = ((bowl_c['bowl_pressure_score'] - bw_min) / (bw_max - bw_min)) * 100.0

bowl_rank = bowl_c.sort_values('bowl_pressure_score', ascending=False).reset_index(drop=True)
bowl_rank['rank'] = bowl_rank.index + 1
bowl_rank['mapped_name'] = bowl_rank['bowler_id'].map(player_map)

print("\n=== TOP 10 BOWLERS UNDER PRESSURE ===")
top10_bowl = bowl_rank.head(10)[['rank', 'bowler_id', 'bowler_name', 'mapped_name', 'hp_balls', 'hp_runs', 'hp_wkts', 'hp_econ', 'hp_sr', 'delta_econ', 'hp_over_success_rate', 'bwpi_100']]
print(top10_bowl.to_string())

bat_rank.to_csv('final_batting_rankings.csv', index=False)
bowl_rank.to_csv('final_bowling_rankings.csv', index=False)
