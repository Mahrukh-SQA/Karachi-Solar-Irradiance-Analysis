#!/usr/bin/env python
# coding: utf-8

# In[21]:


#MONTHLY ENERGY PEAK ANALYSIS 2016
#1.import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#2.load data set
df = pd.read_csv(r"D:\MAHRUKH\APH final semester\research paper\solar-measurementspakistankarachiwb-esmapqc.csv")
df.head()
#convert time column
df['time'] = pd.to_datetime(
    df['time'].str.strip(),
    format="mixed",
    dayfirst= True
)
df['time'].head()
#extract year and month
df['year']= df['time'].dt.year
df['month']=df['time'].dt.month

#filter 2016
df_2016 = df[df['year']==2016].copy()
df_2016['hour'] = df_2016['time'].dt.hour
#clean for null 
df_2016 = df_2016.dropna(subset=['ghi_pyr'])

#convert irradiance into energy
df_2016['energy'] = df_2016['ghi_pyr']*(10/60)

#daily energy energy
daily_energy = df_2016.resample('D',on='time')['energy'].sum()
daily_energy = daily_energy.round(2)
#hourly average
hourly_avg  = df_2016.groupby('hour')['energy'].mean()
#calculate best hour
best_hour = hourly_avg.idxmax()
best_value = hourly_avg.max()

#calculate best day
best_day = daily_energy.idxmax()
worst_day = daily_energy.idxmin()
best_value = daily_energy.max()
worst_value = daily_energy.min()

#monthly energy
monthly_energy =  df_2016.resample('ME',on='time')['energy'].sum()
monthly_energy = monthly_energy.round(2)

#fromat index as month
monthly_energy.index = monthly_energy.index.strftime('%b-%Y')


#identify month with peak energy
best_month = monthly_energy.idxmax()
worst_month = monthly_energy.idxmin()

#unit pelacement
def format_energy(value):
    if value >= 1_000_000:
        return f"{value/1_000_000:.2f} MWh/m²"
    elif value >= 1_000:
        return f"{value/1_000:.2f}KWh/m²"
    else:
        return f"{value:.2f}Wh/m²"

#print result
highest_value = monthly_energy.max()
lowest_value = monthly_energy.min()
print("\n Best Hour for Enegry  Generation:")
print(f"\n Maximum average energy is generated between {best_hour}:00 and {best_hour+1}:00")
print("Average Energy : ",format_energy(best_value))

print("\n Daily Enegry Output:")
print(f"\nDAY WITH MOST ENERGY OUTPUT = {best_day.date()}")
print(format_energy(best_value))
print(f"DAY WITH LEAST ENERGY OUTPUT = {worst_day.date()}")
print(format_energy(worst_value))
print("\n Monthly Enegry Output:")
print("\nBest Month (Highest Solar Energy):", best_month)
print("Energy Value:", format_energy(highest_value))
print("\nWorst Month (Lowest Solar Energy):", worst_month)
print("Energy Value:", format_energy(lowest_value))

#plot graph
#hourly flux
plt.figure(figsize=(10,5))

plt.plot(hourly_avg.index, hourly_avg.values)
plt.xlabel("Hour of Day")
plt.ylabel("Average Energy (Wh/m²)")
plt.title("Average Hourly Solar Energy Production - 2016")

plt.xticks(range(0,24))
plt.grid(True)

plt.show()
#monthly flux
plt.figure(figsize=(12,6))

bars = plt.bar(monthly_energy.index, monthly_energy.values)

# Highlight Best and Worst Month
for i in range(len(monthly_energy)):
    if monthly_energy.index[i] == best_month:
        bars[i].set_edgecolor('green')
        bars[i].set_linewidth(3)
    elif monthly_energy.index[i] == worst_month:
        bars[i].set_edgecolor('red')
        bars[i].set_linewidth(3)

plt.title("Karachi Monthly Solar Energy Output - 2016", fontsize=14)
plt.xlabel("Month", fontsize=12)
plt.ylabel("Energy (Wh/m²)", fontsize=14)
plt.xticks(rotation=40)

plt.tight_layout()
plt.show()


# In[ ]:





# In[ ]:




