import pandas as pd
import numpy as np

# Load processed ball-by-ball
bbb = pd.read_feather('processed_bbb.feather')

# Mapping
path = r'6af458274c1e8_data_pack/Data Pack'
mapping = pd.read_csv(f'{path}/competition_team_player_mapping.csv')
player_map = mapping[['player_id', 'player_name']].drop_duplicates().set_index('player_id')['player_name'].to_dict()

# Flag dots and boundaries
bbb['is_batter_dot'] = (bbb['runs'] == 0) & bbb['is_legal']
bbb['is_batter_boundary'] = bbb['is_four'] | bbb['is_six']

# ----------------- BATTER METRICS -----------------
def get_batting_stats(df):
    return df.groupby(['striker_id', 'striker_name']).agg(
        balls=('runs', 'count'),
        runs=('runs', 'sum'),
        outs=('is_wicket', 'sum'),
        fours=('is_four', 'sum'),
        sixes=('is_six', 'sum'),
        dots=('is_batter_dot', 'sum')
    ).reset_index()

bat_hp = get_batting_stats(bbb[bbb['is_high_pressure']]).rename(columns={
    'balls': 'hp_balls', 'runs': 'hp_runs', 'outs': 'hp_outs',
    'fours': 'hp_fours', 'sixes': 'hp_sixes', 'dots': 'hp_dots'
})

bat_base = get_batting_stats(bbb[~bbb['is_high_pressure']]).rename(columns={
    'balls': 'base_balls', 'runs': 'base_runs', 'outs': 'base_outs',
    'fours': 'base_fours', 'sixes': 'base_sixes', 'dots': 'base_dots'
})

batters = pd.merge(bat_hp, bat_base, on=['striker_id', 'striker_name'], how='left').fillna(0)

# Rates
batters['hp_sr'] = (batters['hp_runs'] / batters['hp_balls']) * 100.0
batters['hp_avg'] = batters['hp_runs'] / np.maximum(1, batters['hp_outs'])
batters['hp_bnd_pct'] = ((batters['hp_fours'] + batters['hp_sixes']) / batters['hp_balls']) * 100.0
batters['hp_dot_pct'] = (batters['hp_dots'] / batters['hp_balls']) * 100.0

batters['base_sr'] = np.where(batters['base_balls'] > 0, (batters['base_runs'] / batters['base_balls']) * 100.0, 130.0)
batters['base_avg'] = np.where(batters['base_outs'] > 0, batters['base_runs'] / batters['base_outs'], 25.0)

# Elevation / Deltas
batters['delta_sr'] = batters['hp_sr'] - batters['base_sr']
batters['avg_ratio'] = batters['hp_avg'] / np.maximum(10.0, batters['base_avg'])

# Batter Match Consistency:
# Group by match_id, striker_id in HP
hp_bat_inns = bbb[bbb['is_high_pressure']].groupby(['match_id', 'striker_id']).agg(
    inns_runs=('runs', 'sum'),
    inns_balls=('runs', 'count'),
    inns_outs=('is_wicket', 'sum')
).reset_index()
hp_bat_inns['inns_sr'] = (hp_bat_inns['inns_runs'] / hp_bat_inns['inns_balls']) * 100.0
# Success inning: balls >= 8 and (inns_sr >= 135 or inns_runs >= 20)
hp_bat_inns['is_success'] = (hp_bat_inns['inns_balls'] >= 8) & ((hp_bat_inns['inns_sr'] >= 135.0) | (hp_bat_inns['inns_runs'] >= 20.0))

bat_consistency = hp_bat_inns.groupby('striker_id').agg(
    hp_inns_count=('match_id', 'count'),
    hp_success_count=('is_success', 'sum')
).reset_index()
bat_consistency['hp_success_rate'] = (bat_consistency['hp_success_count'] / bat_consistency['hp_inns_count']) * 100.0

batters = batters.merge(bat_consistency, on='striker_id', how='left').fillna(0)

# Filter batters with minimum HP balls >= 150
bat_cand = batters[batters['hp_balls'] >= 150].copy()

# ----------------- BOWLER METRICS -----------------
def get_bowling_stats(df):
    return df.groupby(['bowler_id', 'bowler_name']).agg(
        balls=('is_legal', 'sum'),
        runs=('bowler_runs', 'sum'),
        wickets=('is_bowler_wicket', 'sum'),
        fours=('is_four', 'sum'),
        sixes=('is_six', 'sum'),
        dots=('is_dot', 'sum')
    ).reset_index()

bowl_hp = get_bowling_stats(bbb[bbb['is_high_pressure']]).rename(columns={
    'balls': 'hp_balls', 'runs': 'hp_runs', 'wickets': 'hp_wkts',
    'fours': 'hp_fours', 'sixes': 'hp_sixes', 'dots': 'hp_dots'
})

bowl_base = get_bowling_stats(bbb[~bbb['is_high_pressure']]).rename(columns={
    'balls': 'base_balls', 'runs': 'base_runs', 'wickets': 'base_wkts',
    'fours': 'base_fours', 'sixes': 'base_sixes', 'dots': 'base_dots'
})

bowlers = pd.merge(bowl_hp, bowl_base, on=['bowler_id', 'bowler_name'], how='left').fillna(0)

bowlers['hp_econ'] = (bowlers['hp_runs'] / bowlers['hp_balls']) * 6.0
bowlers['hp_sr'] = bowlers['hp_balls'] / np.maximum(1, bowlers['hp_wkts'])
bowlers['hp_avg'] = bowlers['hp_runs'] / np.maximum(1, bowlers['hp_wkts'])
bowlers['hp_dot_pct'] = (bowlers['hp_dots'] / bowlers['hp_balls']) * 100.0
bowlers['hp_bnd_pct'] = ((bowlers['hp_fours'] + bowlers['hp_sixes']) / bowlers['hp_balls']) * 100.0

bowlers['base_econ'] = np.where(bowlers['base_balls'] > 0, (bowlers['base_runs'] / bowlers['base_balls']) * 6.0, 8.5)
bowlers['base_sr'] = np.where(bowlers['base_wkts'] > 0, bowlers['base_balls'] / bowlers['base_wkts'], 20.0)

# Elevation / Deltas: positive delta means BETTER under pressure!
bowlers['delta_econ'] = bowlers['base_econ'] - bowlers['hp_econ']
bowlers['delta_sr'] = bowlers['base_sr'] - bowlers['hp_sr']

# Bowler Match Consistency:
# Group by match_id, overid, bowler_id in HP (over-level performance)
hp_bowl_overs = bbb[bbb['is_high_pressure']].groupby(['match_id', 'overid', 'bowler_id']).agg(
    over_balls=('is_legal', 'sum'),
    over_runs=('bowler_runs', 'sum'),
    over_wkts=('is_bowler_wicket', 'sum')
).reset_index()
# Success over: (over_runs <= 8) or (over_wkts >= 1)
hp_bowl_overs['is_success'] = (hp_bowl_overs['over_runs'] <= 8) | (hp_bowl_overs['over_wkts'] >= 1)

bowl_consistency = hp_bowl_overs.groupby('bowler_id').agg(
    hp_overs_count=('overid', 'count'),
    hp_success_overs=('is_success', 'sum')
).reset_index()
bowl_consistency['hp_over_success_rate'] = (bowl_consistency['hp_success_overs'] / bowl_consistency['hp_overs_count']) * 100.0

bowlers = bowlers.merge(bowl_consistency, on='bowler_id', how='left').fillna(0)

# Filter bowlers with minimum HP balls >= 150
bowl_cand = bowlers[bowlers['hp_balls'] >= 150].copy()

print("Batting candidates (>= 150 HP balls):", len(bat_cand))
print("Bowling candidates (>= 150 HP balls):", len(bowl_cand))

bat_cand.to_csv('batting_candidates.csv', index=False)
bowl_cand.to_csv('bowling_candidates.csv', index=False)
print("Saved candidate metrics to CSV.")
