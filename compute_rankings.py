import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
import os

path = r'6af458274c1e8_data_pack/Data Pack'

print("Loading data...")
matches = pd.read_csv(f'{path}/matches.csv')
bbb = pd.read_csv(f'{path}/ball_by_ball.csv')
comp = pd.read_csv(f'{path}/competitions.csv')
mapping = pd.read_csv(f'{path}/competition_team_player_mapping.csv')

# Unique player mapping
player_map = mapping[['player_id', 'player_name']].drop_duplicates().set_index('player_id')['player_name'].to_dict()

# Merge competition details
matches = matches.merge(comp[['comp_id', 'match_format', 'season']], on='comp_id', how='left')

# Merge match context into bbb
match_cols = ['match_id', 'comp_id', 'match_format', 'season', 'knock_out', 'stage', 
              'win_team_id', 'revised_target', 'first_inn_revised_overs', 'second_inn_revised_overs']
bbb = bbb.merge(matches[match_cols], on='match_id', how='left')

# Sort chronologically
bbb = bbb.sort_values(['match_id', 'innings', 'overid', 'over_ball_num']).reset_index(drop=True)

# Ball runs and legal ball flag
bbb['ball_runs_team'] = bbb['runs'] + bbb['extras1_runs'] + bbb['extras_2_runs']
bbb['is_legal'] = ~bbb['extras_type'].isin(['wide', 'Overstep'])

# Bowler runs: runs + extras except byes and legbyes
bbb['bowler_runs'] = np.where(bbb['extras_type'].isin(['byes', 'legbyes']), 0, bbb['runs'] + bbb['extras1_runs'] + bbb['extras_2_runs'])

# Bowler wickets: Caught, Bowled, LBW, Stump, Hit Wicket
bbb['is_bowler_wicket'] = bbb['dismissal_type'].isin(['Caught', 'Bowled', 'LBW', 'Stump', 'Hit Wicket'])

# Cumulative match states
bbb['cum_runs'] = bbb.groupby(['match_id', 'innings'])['ball_runs_team'].cumsum()
bbb['cum_wickets'] = bbb.groupby(['match_id', 'innings'])['is_wicket'].cumsum()
bbb['legal_balls_bowled'] = bbb.groupby(['match_id', 'innings'])['is_legal'].cumsum()

# State BEFORE the delivery
bbb['runs_before'] = bbb['cum_runs'] - bbb['ball_runs_team']
bbb['wickets_before'] = bbb['cum_wickets'] - bbb['is_wicket']
bbb['legal_balls_before'] = bbb['legal_balls_bowled'] - bbb['is_legal']

# Innings 1 totals
inn1_totals = bbb[bbb['innings'] == 1].groupby('match_id')['ball_runs_team'].sum().rename('inn1_total')
bbb = bbb.merge(inn1_totals, on='match_id', how='left')

# Target determination
bbb['target'] = np.where(bbb['revised_target'].notna(), bbb['revised_target'], bbb['inn1_total'] + 1)

# Balls total per innings (recall second_inn_revised_overs is balls, not overs)
bbb['balls_total'] = np.where(
    bbb['innings'] == 1,
    np.where(bbb['first_inn_revised_overs'].notna(), bbb['first_inn_revised_overs'], 120.0),
    np.where(bbb['second_inn_revised_overs'].notna(), bbb['second_inn_revised_overs'], 120.0)
)

bbb['balls_rem'] = np.maximum(0, bbb['balls_total'] - bbb['legal_balls_before'])
bbb['wickets_in_hand'] = np.maximum(0, 10 - bbb['wickets_before'])
bbb['runs_needed'] = np.maximum(0, bbb['target'] - bbb['runs_before'])
bbb['rrr'] = np.where(bbb['balls_rem'] > 0, (bbb['runs_needed'] / bbb['balls_rem']) * 6.0, 36.0)

# Innings 2 Win Probability model
print("Training Win Probability model...")
inn2_idx = (bbb['innings'] == 2) & bbb['win_team_id'].notna() & (bbb['target'] > 0)
features = ['runs_needed', 'balls_rem', 'wickets_in_hand', 'rrr']
clf = LogisticRegression(max_iter=1000)
clf.fit(bbb.loc[inn2_idx, features], (bbb.loc[inn2_idx, 'win_team_id'] == bbb.loc[inn2_idx, 'batting_team_id']).astype(int))

bbb['wp'] = 0.5
bbb.loc[inn2_idx, 'wp'] = clf.predict_proba(bbb.loc[inn2_idx, features])[:, 1]

# MPI Calculation
print("Calculating Match Pressure Index (MPI)...")
mpi = np.zeros(len(bbb))

# Super overs (innings 3 & 4)
super_over = bbb['innings'].isin([3, 4])
mpi[super_over] = 10.0

# Innings 2 calculation
inn2_mask = (bbb['innings'] == 2)
wp2 = bbb.loc[inn2_mask, 'wp']
rrr2 = bbb.loc[inn2_mask, 'rrr']
wih2 = bbb.loc[inn2_mask, 'wickets_in_hand']
brem2 = bbb.loc[inn2_mask, 'balls_rem']

p_tension = 4.0 * wp2 * (1.0 - wp2) * 3.0
p_rrr = np.clip((rrr2 - 8.4) / 2.0, 0, 3.5)
p_wkt = np.clip((10.0 - wih2) / 2.5, 0, 2.5)
p_death = np.where((brem2 <= 30) & (wp2 >= 0.05) & (wp2 <= 0.95), (30 - brem2) / 30.0 * 2.0, 0.0)

mpi_inn2 = p_tension + p_rrr + p_wkt + p_death
# Dampen if game is essentially over (blowout)
mpi_inn2 = np.where((wp2 < 0.02) | (wp2 > 0.98), mpi_inn2 * 0.4, mpi_inn2)

ko2 = (bbb.loc[inn2_mask, 'knock_out'] == 1) | bbb.loc[inn2_mask, 'stage'].isin(['Final', 'Qualifier', 'Eliminator', 'Semi Final'])
mpi_inn2 = np.where(ko2, mpi_inn2 * 1.15, mpi_inn2)
mpi[inn2_mask] = np.clip(mpi_inn2, 0.0, 10.0)

# Innings 1 calculation
inn1_mask = (bbb['innings'] == 1)
over1 = bbb.loc[inn1_mask, 'overid']
wkt_lost1 = bbb.loc[inn1_mask, 'wickets_before']
mpi_inn1 = np.full(inn1_mask.sum(), 3.5)

# Crisis in powerplay (overs 1-6)
mpi_inn1 = np.where((over1 <= 6) & (wkt_lost1 >= 3), 7.5, mpi_inn1)
mpi_inn1 = np.where((over1 <= 6) & (wkt_lost1 == 2), 5.5, mpi_inn1)

# Crisis in middle overs (overs 7-15)
mpi_inn1 = np.where((over1 > 6) & (over1 <= 15) & (wkt_lost1 >= 4), 7.8, mpi_inn1)
mpi_inn1 = np.where((over1 > 6) & (over1 <= 15) & (wkt_lost1 == 3), 5.8, mpi_inn1)

# Death overs (overs 16-20)
mpi_inn1 = np.where(over1 == 16, 6.0, mpi_inn1)
mpi_inn1 = np.where(over1 == 17, 6.8, mpi_inn1)
mpi_inn1 = np.where(over1 == 18, 7.5, mpi_inn1)
mpi_inn1 = np.where(over1 == 19, 8.2, mpi_inn1)
mpi_inn1 = np.where(over1 >= 20, 8.8, mpi_inn1)

ko1 = (bbb.loc[inn1_mask, 'knock_out'] == 1) | bbb.loc[inn1_mask, 'stage'].isin(['Final', 'Qualifier', 'Eliminator', 'Semi Final'])
mpi_inn1 = np.where(ko1, mpi_inn1 * 1.15, mpi_inn1)
mpi[inn1_mask] = np.clip(mpi_inn1, 0.0, 10.0)

bbb['mpi'] = mpi
bbb['is_high_pressure'] = bbb['mpi'] >= 6.5
bbb['is_dot'] = (bbb['bowler_runs'] == 0) & bbb['is_legal']
bbb['is_boundary'] = bbb['is_four'] | bbb['is_six']

print(f"Total deliveries: {len(bbb)}")
print(f"High pressure deliveries: {bbb['is_high_pressure'].sum()} ({bbb['is_high_pressure'].mean()*100:.2f}%)")

# Save processed sample for verification
bbb.to_feather('processed_bbb.feather')
print("Processed data saved to feather format.")
