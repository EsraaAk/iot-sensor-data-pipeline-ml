import pandas as pd
import json
from pathlib import Path

# 1) Find the folder of this script 
BASE_DIR = Path(__file__).resolve().parent

# 2) Build file paths
clean_path = BASE_DIR / "clean_data.csv"
bad_path = BASE_DIR / "bad_rows.json"

# 3) Load outputs
df = pd.read_csv(clean_path)

with open(bad_path, "r", encoding="utf-8") as f:
    bad_rows = json.load(f)



print("\n=== STEP 2: WHAT DID I PRODUCE? ===")
print("Rows, Cols:", df.shape)
print("Columns:", list(df.columns))
print(df.head())

print("\nBad rows count:", len(bad_rows))

print("\n=== STEP 3: TYPES ===")
print(df.dtypes)
print("\n=== STEP 3: MISSING VALUES ===")
print(df.isna().sum()) # Show missing values per column


print("\n=== STEP 4: SANITY CHECKS ===")
print("temp_c min/max:", df["temp_c"].min(), df["temp_c"].max())  #find the min and max temperature values
print("humidity_pct min/max:", df["humidity_pct"].min(), df["humidity_pct"].max())

print("humidity < 0 count:", (df["humidity_pct"] < 0).sum()) #count how many humidity values are less than 0
print("humidity > 100 count:", (df["humidity_pct"] > 100).sum())

print("unique devices:", df["device_id"].nunique()) #How many different devices are in my dataset



print("\n=== STEP 5: TINY INSIGHTS ===")
print("\nReadings per status:")
print(df["status"].value_counts(dropna=False)) #count how many readings per status, including NaN values

print("\nAverage temperature by site:")
print(df.groupby("site")["temp_c"].mean()) #calculate the average temperature for each site

print("\nSite with highest average humidity:")
avg_h = df.groupby("site")["humidity_pct"].mean().sort_values(ascending=False) 
print(avg_h)
print("TOP:", avg_h.index[0], avg_h.iloc[0]) #print the site with the highest average humidity and its value

from collections import Counter 

reasons = [r.get("reason", "UNKNOWN") for r in bad_rows]
print("Top bad-row reasons:") 
print(Counter(reasons).most_common(10)) 


import matplotlib.pyplot as plt


# --- Plot 1 (Temp distribution) ---

sorted_temps = df["temp_c"].dropna().sort_values() #drop NaN values and sort
print("\nTemp values (sorted):") 
print(sorted_temps.to_string(index=False)) # print all sorted temperature values without index
print("Count:", len(sorted_temps))

temps = sorted_temps.values

plt.figure()
plt.scatter(range(len(temps)), temps)
plt.title("Temperature readings (temp_c) — raw points")
plt.xlabel("reading index")
plt.ylabel("temp_c")
plt.axhline(y=0, linestyle="--")
plt.show()


# --- Plot 2 (Humidity distribution) ---

sorted_hum = df["humidity_pct"].dropna().sort_values()
print("\nHumidity values (sorted):")
print(sorted_hum.to_string(index=False))
print("Count:", len(sorted_hum))

hum = sorted_hum.values

plt.figure()
plt.scatter(range(len(hum)), hum)
plt.title("Humidity readings (humidity_pct) — raw points")
plt.xlabel("reading index")
plt.ylabel("humidity_pct")
plt.axhline(y=0, linestyle="--")    # lower bound
plt.axhline(y=100, linestyle="--")  # upper bound
plt.show()


# --- Plot 3 (Temp by site) ---

sites = sorted(df["site"].dropna().unique())

plt.figure()

for i, s in enumerate(sites):
    vals = df.loc[df["site"] == s, "temp_c"].dropna().values
    
    # plot each reading as a dot at x=i
    plt.scatter([i] * len(vals), vals)
    
    # plot the mean as a bigger X (if there are values)
    if len(vals) > 0:
        plt.scatter([i], [vals.mean()], marker="x", s=100)

plt.title("Temperature by site (dots = readings, X = mean)")
plt.xlabel("site")
plt.ylabel("temp_c")
plt.xticks(range(len(sites)), sites)
plt.axhline(y=0, linestyle="--")
plt.show()


# --- Plot 4 (Humidity by site) ---

sites = sorted(df.dropna(subset=["humidity_pct"])["site"].unique())

plt.figure()

for i, s in enumerate(sites):
    vals = df.loc[df["site"] == s, "humidity_pct"].dropna().values #get humidity values for site s
    
    # dots = each reading
    plt.scatter([i] * len(vals), vals)
    
    # X = mean
    if len(vals) > 0:
        plt.scatter([i], [vals.mean()], marker="x", s=100)

plt.title("Humidity by site (dots = readings, X = mean)")
plt.xlabel("site")
plt.ylabel("humidity_pct")
plt.xticks(range(len(sites)), sites)
plt.axhline(y=0, linestyle="--")
plt.axhline(y=100, linestyle="--")
plt.show()


# --- Plot 5: Counts per status ---

status_counts = df["status"].value_counts(dropna=False)

print("\nStatus counts:")
print(status_counts)

plt.figure()
plt.bar(status_counts.index.astype(str), status_counts.values) #convert index to str for better x-axis labels
plt.title("Readings per status")
plt.xlabel("status")
plt.ylabel("count")
plt.show()



# --- Plot 6: Counts per site ---

site_counts = df["site"].value_counts(dropna=False)

print("\nSite counts:")
print(site_counts)

plt.figure()
plt.bar(site_counts.index.astype(str), site_counts.values)
plt.title("Readings per site")
plt.xlabel("site")
plt.ylabel("count")
plt.show()


# --- Plot 7: Relationship (temp vs humidity) ---

sub = df.dropna(subset=["temp_c", "humidity_pct"])

plt.figure()
plt.scatter(sub["temp_c"], sub["humidity_pct"])
plt.title("Temp vs Humidity")
plt.xlabel("temp_c")
plt.ylabel("humidity_pct")
plt.axvline(x=0, linestyle="--")     # temp reference
plt.axhline(y=0, linestyle="--")     # humidity lower bound
plt.axhline(y=100, linestyle="--")   # humidity upper bound
plt.show()

print("\nTemp/Humidity pairs used:", len(sub))
print(sub[["site", "status", "temp_c", "humidity_pct"]])


# =========================
#  ANALYTICS
# =========================

df.groupby("site")["temp_c"].mean()
df["status"].value_counts(dropna=False)
df.sort_values("temp_c", ascending=False).head(5)


avg_temp_by_site = df.groupby("site")["temp_c"].mean().sort_values(ascending=False)
top_site_temp = avg_temp_by_site.index[0]
top_site_temp_value = avg_temp_by_site.iloc[0]

print(avg_temp_by_site)
print("Highest avg temp site:", top_site_temp, top_site_temp_value)

avg_hum_by_site = df.groupby("site")["humidity_pct"].mean().sort_values(ascending=False)
print(avg_hum_by_site)
print("Highest avg humidity site:", avg_hum_by_site.index[0], avg_hum_by_site.iloc[0])

device_counts = df["device_id"].value_counts()
print(device_counts.head(10))
print("Most readings device:", device_counts.index[0], device_counts.iloc[0])

status_by_site = df.groupby(["site", "status"]).size().unstack(fill_value=0)
print(status_by_site)

status_by_site = df.groupby(["site", "status"]).size().unstack(fill_value=0)
print(status_by_site)
if "WARN" in status_by_site.columns:
    print("Most WARN:", status_by_site["WARN"].idxmax(), status_by_site["WARN"].max())

if "ERROR" in status_by_site.columns:
    print("Most ERROR:", status_by_site["ERROR"].idxmax(), status_by_site["ERROR"].max())
status_pct_by_site = status_by_site.div(status_by_site.sum(axis=1), axis=0) * 100
print(status_pct_by_site.round(2))


top5_hot = df.sort_values("temp_c", ascending=False).head(5)
top5_cold = df.sort_values("temp_c", ascending=True).head(5)

print("Top 5 hottest:\n", top5_hot[["timestamp","site","device_id","status","temp_c","humidity_pct"]])
print("Top 5 coldest:\n", top5_cold[["timestamp","site","device_id","status","temp_c","humidity_pct"]])

top5_humid = df.sort_values("humidity_pct", ascending=False).head(5)
top5_dry = df.sort_values("humidity_pct", ascending=True).head(5)

print("Top 5 highest humidity:\n", top5_humid[["timestamp","site","device_id","status","temp_c","humidity_pct"]])
print("Top 5 lowest humidity:\n", top5_dry[["timestamp","site","device_id","status","temp_c","humidity_pct"]])

df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
hours = df["timestamp"].dt.hour
busiest_hour = hours.value_counts().sort_values(ascending=False)
print(busiest_hour)
print("Busiest hour:", busiest_hour.index[0], busiest_hour.iloc[0])

dow = df["timestamp"].dt.day_name()
busiest_dow = dow.value_counts()
print(busiest_dow)
print("Busiest day-of-week:", busiest_dow.index[0], busiest_dow.iloc[0])

