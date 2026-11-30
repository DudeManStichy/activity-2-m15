import pandas as pd

print('--- PANDAS SERIES ---')
scores = [98500, 87200, 76400, 65100, 54800]
players = pd.Series(scores, index=['NightWolf', 'StarBlaze', 'PixelKing', 'CyberFox', 'IronStorm'])
print(players)

print()
print('--- PANDAS DATAFRAME ---')
data = {
    'Player': ['NightWolf', 'StarBlaze', 'PixelKing', 'CyberFox', 'IronStorm'],
    'Level': [42,38,35,30,27],
    'Score': [98500, 87200, 76400, 65100, 54800],
    'Wins': [210,185,162,140,118]
}
df = pd.DataFrame(data)
print(df)

print()
print('--- ACESSING ROWS ---')
print('Row 0 (top player):')
print(df.loc[0])
print()
print('Rows 2 & 3')
print(df.loc[2:3])

print()
print('--- READING A CSV FILE ---')
full_df = pd.read_csv("C:\\Users\\daniy\\Downloads\\leaderboard.csv")
print('first 5 rows (head)')
print(full_df.head())
print()
print('Last 3 rows (tail)')
print(full_df.tail(3))
print('Dataset info')
print(full_df.info())

print()
print('------ CLEANING DATA ------')
print('Rows with missing values removed (dropna)')
clean_df = full_df.dropna()
print(clean_df.to_string())
print()
print('Missing values filled with 0 (fillna)')
filled_df = full_df.fillna(0)
print(filled_df.to_string())
