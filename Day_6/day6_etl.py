import json
with open("raw_data.json", "r") as f:
    raw_data = json.load(f)


def clean_site (site):
    if site is None:
        return None
    
    if not isinstance(site, str):
        return None
    site = site.strip().lower()
    site= site.replace(" ", "-")
    return site

def clean_status(status):
    if status is None:
        return "unknown"

    if not isinstance(status, str):
        return "unknown"

    status = status.strip().lower()

    if status in ["ok", "okay"]:
        return "ok"
    elif status in ["warn", "warning"]:
        return "warn"
    elif status in ["err", "error"]:
        return "error"
    else:
        return "unknown"
    

def to_float(value):
    if value is None:
        return None

    if isinstance(value, (int, float)):
        return float(value)

    if isinstance(value, str):
        v = value.strip()

        if v.lower() in ["n/a", "na", "none", "null", ""]:
            return None

        if v.endswith("%"):
            v = v[:-1].strip()

        try:
            return float(v)
        except ValueError:
            return None

    return None

    
def get_humidity_pct(row):
    if "humidity_pct" in row:
        return to_float(row["humidity_pct"])
    elif "humidity" in row:
        return to_float(row["humidity"])
    elif "hum" in row:
        return to_float(row["hum"])
    else:
        return None

def validate_humidity(humidity):
    if humidity is None:
        return True, None

    if 0 <= humidity <= 100:
        return True, humidity

    return False, humidity


def get_temperature_c(row):
    if "temperature_c" in row:
        return to_float(row["temperature_c"])
    elif "temp_c" in row:
        return to_float(row["temp_c"])
    elif "temperature" in row:
        return to_float(row["temperature"])
    elif "temp" in row:
        return to_float(row["temp"])
    elif "temp_f" in row:
        temp_f = to_float(row["temp_f"])
        if temp_f is not None:
            C = (temp_f - 32) * 5.0 / 9.0
            return C
        else:
            return None
    else:
        return None
    

def clean_device_id(value):
    if value is None:
        return None
    if not isinstance(value, str):
        return None
    v = value.strip()
    return v if v != "" else None


def validate_temp(temp_c):
    if temp_c is None:
        return True, None  # missing is allowed (like humidity)
    if -40 <= temp_c <= 85:
        return True, temp_c
    return False, temp_c

def make_reading_id(device_id, ts):
    return f"{device_id}__{ts}"



from datetime import datetime

Timestamp_Fmt = [
    "%Y-%m-%d %H:%M:%S",
    "%Y/%m/%d %H:%M:%S",
    "%d-%m-%Y %H:%M",
    "%Y-%m-%dT%H:%M:%SZ",
]

def parse_ts(value):
    if value is None:
        return None
    if not isinstance(value, str):
        return None

    v = value.strip()
    if v == "" or v.lower() in ["n/a", "na", "null", "none"]:
        return None

    for fmt in Timestamp_Fmt:
        try:
            dt = datetime.strptime(v, fmt)
            return dt.strftime("%Y-%m-%dT%H:%M:%S")
        except ValueError:
            pass

    return None


clean_rows= []
bad_rows= []
seen= set()

for row in raw_data:
    device_id = clean_device_id(row.get("device_id"))
    if device_id is None:
        bad_rows.append({"row": row, "reason": "missing device_id"})            
        continue    
    
    ts = parse_ts(row.get("timestamp"))
    if ts is None:
        bad_rows.append({"row": row, "reason": "invalid timestamp"})            
        continue

    key = device_id, ts
    if key in seen:
        bad_rows.append({"row": row, "reason": "duplicate"})            
        continue
    seen.add(key)   

    temp_c = get_temperature_c (row)
    is_valid, cleaned_temp = validate_temp (temp_c)
    if not is_valid:
        bad_rows.append({"row": row, "reason": "temperature out of range"})            
        continue

    humidity = get_humidity_pct (row)
    is_valid, cleaned_humidity = validate_humidity (humidity)
    if not is_valid:
        bad_rows.append({"row": row, "reason": "humidity out of range"})            
        continue    

    clean_rows.append({
        "reading_id": make_reading_id(device_id, ts),
        "device_id": device_id,
        "ts": ts,
        "temp_c": cleaned_temp,
        "humidity_pct": cleaned_humidity,               
        "status": clean_status(row.get("status")),
        "site": clean_site(row.get("site")),
    })

import csv
with open("clean_data.csv", "w", newline="", encoding="utf-8") as f:
     fieldnames = ["reading_id", "device_id", "ts", "temp_c", "humidity_pct", "status", "site"]
     w = csv.DictWriter(f, fieldnames=fieldnames)
     w.writeheader()
     w.writerows(clean_rows)

with open("bad_rows.json", "w", encoding="utf-8") as f:
    json.dump(bad_rows, f, ensure_ascii=False, indent=2)

print("WROTE: clean_data.csv, bad_rows.json")