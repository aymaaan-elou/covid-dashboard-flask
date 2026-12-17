
import pandas as pd
import sqlite3

df = pd.read_csv('data/weekly-growth-covid-deaths.csv')

df = df.rename(columns={
    'Entity': 'region',
    'Day': 'date',
    'Weekly death growth (%)': 'weekly_death_growth'
})

df = df[['region', 'Code', 'date', 'weekly_death_growth']]
df = df.dropna(subset=['region', 'date'])
df['date'] = pd.to_datetime(df['date']).dt.strftime('%Y-%m-%d')
df['weekly_death_growth'] = pd.to_numeric(df['weekly_death_growth'], errors='coerce').fillna(0)

keep = [
    'Africa', 'Asia', 'Europe', 'North America', 'South America', 'Oceania', 'World',
    'France', 'Morocco', 'Germany', 'Spain', 'Italy', 'United States', 'China', 'India'
]
df = df[df['region'].isin(keep)]

conn = sqlite3.connect('data/covid.db')
df.to_sql('weekly_death_growth', conn, if_exists='replace', index=False)
conn.close()

print(f"Database created: {len(df)} rows")
