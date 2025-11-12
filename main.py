#%%
import pandas as pd
daily_2024 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2024_daily.csv')
hourly_2024 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2024_hourly.csv')
monthly_2024 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2024_monthly.csv')
yearly_2024 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2024_yearly.csv')

daily_2023 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2023_daily.csv')
hourly_2023 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2023_hourly.csv')
monthly_2023 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2023_monthly.csv')
yearly_2023 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2023_yearly.csv')

daily_2022 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2022_daily.csv')
hourly_2022 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2022_hourly.csv')
monthly_2022 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2022_monthly.csv')
yearly_2022 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2022_yearly.csv')

daily_2021 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2021_daily.csv')
hourly_2021 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2021_hourly.csv')
monthly_2021 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2021_monthly.csv')
yearly_2021 = pd.read_csv('C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/datasets/US-FLA-FPL_2021_yearly.csv')

#%%
daily_2021

#%%
import pandas as pd

# Dicionário pra facilitar
files = {
    "daily": [daily_2021, daily_2022, daily_2023, daily_2024],
    "hourly": [hourly_2021, hourly_2022, hourly_2023, hourly_2024],
    "monthly": [monthly_2021, monthly_2022, monthly_2023, monthly_2024],
    "yearly": [yearly_2021, yearly_2022, yearly_2023, yearly_2024]
}

# Concatenar todos os anos por tipo
combined = {}
for name, dfs in files.items():
    combined[name] = pd.concat(dfs, ignore_index=True)
    print(f"{name} shape:", combined[name].shape)



#%%
combined["daily"]["year"] = pd.to_datetime(combined["daily"]["Datetime (UTC)"]).dt.year

#%%
for name, df in combined.items():
    df.to_csv(f"C:/Users/leona/Desktop/Masters/Data Mungin/Second group Project/cleaned/{name}_2021_2024.csv", index=False)

#%%
