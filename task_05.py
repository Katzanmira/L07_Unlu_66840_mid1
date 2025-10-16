import pandas as pd

df = pd.read_csv('Seattle2014.csv')

df['DATE'] = pd.to_datetime(df['DATE'], format='%Y%m%d')

month = 7
df_month = df[df['DATE'].dt.month == month]

rainy_days = df_month[df_month['PRCP'] > 0]

num_rainy_days = len(rainy_days)

min_rain = rainy_days['PRCP'].min()
mean_rain = rainy_days['PRCP'].mean()
max_rain = rainy_days['PRCP'].max()

total_rainfall = df_month['PRCP'].sum()

print(f"Results for Month {month}:")
print(f"Number of days with rain: {num_rainy_days}")
print(f"Minimum daily rainfall on rainy days: {min_rain}")
print(f"Mean daily rainfall on rainy days: {mean_rain}")
print(f"Maximum daily rainfall on rainy days: {max_rain}")
print(f"Total rainfall for the entire month: {total_rainfall}")
