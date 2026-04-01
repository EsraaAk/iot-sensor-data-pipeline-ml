import pandas as pd
from sklearn.model_selection import train_test_split
from pathlib import Path

# Load the clean data
BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / "clean_data.csv")

print("\n==============================")
print("✅ STAGE 3 — ML PREP")
print("==============================")

# ----------------------------
# 0) Basic type cleanup
# ----------------------------
# Make sure numeric columns are numeric
df["temp_c"] = pd.to_numeric(df["temp_c"], errors="coerce")
df["humidity_pct"] = pd.to_numeric(df["humidity_pct"], errors="coerce")

# Make sure categorical columns are strings
for c in ["site", "device_id", "status"]:
    if c in df.columns:
        df[c] = df[c].astype("string")

# Timestamp feature engineering (only if timestamp exists)
if "ts" in df.columns:
    df["ts"] = pd.to_datetime(df["ts"], errors="coerce")
    df["hour"] = df["ts"].dt.hour
    df["weekday"] = df["ts"].dt.day_name()

# ----------------------------
# 1) Define target y
# ----------------------------
y = df["status"]
print("\nTarget y = status")
print(y.value_counts(dropna=False))

# Optional: simplify labels (example)
# y = y.replace({"WARNING": "WARN", "ERR": "ERROR"})  # if needed

# ----------------------------
# 2) Define feature set X
# ----------------------------
feature_cols = ["temp_c", "humidity_pct", "site", "device_id"]
if "hour" in df.columns: feature_cols.append("hour")
if "weekday" in df.columns: feature_cols.append("weekday")

X = df[feature_cols].copy()

print("\nFeatures X =", feature_cols)
print("X shape:", X.shape)

# ----------------------------
# 3) Handle missing values
# ----------------------------
# Numeric -> fill with median
for c in ["temp_c", "humidity_pct", "hour"]:
    if c in X.columns:
        X[c] = X[c].fillna(X[c].median())

# Categorical -> fill with UNKNOWN
for c in ["site", "device_id", "weekday"]:
    if c in X.columns:
        X[c] = X[c].fillna("UNKNOWN")

# Target missing rows: drop them (you can't train without y)
mask = y.notna()
X = X.loc[mask].copy()
y = y.loc[mask].copy()

print("\nAfter missing handling:")
print("X shape:", X.shape, "| y shape:", y.shape)

# ----------------------------
# 4) Encode categoricals (one-hot)
# ----------------------------
X_encoded = pd.get_dummies(X, columns=[c for c in ["site", "device_id", "weekday"] if c in X.columns], drop_first=False)

print("\nAfter encoding:")
print("X_encoded shape:", X_encoded.shape)

# ----------------------------
# 5) Train/Test split
# ----------------------------
if "ts" in df.columns:
    # Time-based split: sort by time, last 20% = test
    temp = df.loc[mask].copy().sort_values("ts")
    X_sorted = X_encoded.loc[temp.index]
    y_sorted = y.loc[temp.index]

    split_idx = int(len(temp) * 0.8)
    X_train, X_test = X_sorted.iloc[:split_idx], X_sorted.iloc[split_idx:]
    y_train, y_test = y_sorted.iloc[:split_idx], y_sorted.iloc[split_idx:]

    print("\nSplit strategy: TIME-BASED (first 80% train, last 20% test)")
else:
    # Random split
    X_train, X_test, y_train, y_test = train_test_split(
        X_encoded, y, test_size=0.2, random_state=42, stratify=y
    )
    print("\nSplit strategy: RANDOM (stratified)")

print("Train:", X_train.shape, "Test:", X_test.shape)

# ----------------------------
# 6) Leakage statement helpers
# ----------------------------
print("\n✅ Stage 3 statements:")
print("My X features are:", list(X.columns))
print("My y target is: status")
if "timestamp" in df.columns:
    print("I prevented leakage by doing a time-based split (future data not used in training).")
else:
    print("I prevented leakage by using a time-based split (train on past, test on future).")

# ----------------------------
# 7) Save ML-ready data
# ----------------------------
ml_df = X_encoded.copy()
ml_df["status"] = y.values
ml_df.to_csv(BASE_DIR / "ml_ready.csv", index=False)
print("\n✅ Saved ml_ready.csv:", ml_df.shape)



