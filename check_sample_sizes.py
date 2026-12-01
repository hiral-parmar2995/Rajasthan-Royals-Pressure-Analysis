import pandas as pd
import numpy as np

# Load processed ball-by-ball
bbb = pd.read_feather('processed_bbb.feather')

print("Loaded processed data.")

# Dot ball for batter: runs == 0 and is_legal
bbb['is_batter_dot'] = (bbb['runs'] == 0) & bbb['is_legal']
bbb['is_batter_boundary'] = bbb['is_four'] | bbb['is_six']

# Match level high pressure innings tracking
# Batter inning key: match_id, striker_id
# Bowler inning key: match_id, bowler_id

# Let's check sample sizes
bat_hp = bbb[bbb['is_high_pressure']].groupby(['striker_id', 'striker_name'])['runs'].count()
print("Batters with >= 100 HP balls:", (bat_hp >= 100).sum())
print("Batters with >= 150 HP balls:", (bat_hp >= 150).sum())
print("Batters with >= 200 HP balls:", (bat_hp >= 200).sum())

bowl_hp = bbb[bbb['is_high_pressure']].groupby(['bowler_id', 'bowler_name'])['is_legal'].sum()
print("Bowlers with >= 100 HP balls:", (bowl_hp >= 100).sum())
print("Bowlers with >= 150 HP balls:", (bowl_hp >= 150).sum())
print("Bowlers with >= 200 HP balls:", (bowl_hp >= 200).sum())
