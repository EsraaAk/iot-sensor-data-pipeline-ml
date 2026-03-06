import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

ml_df = pd.read_csv(BASE_DIR / "ml_ready.csv")
print("Loaded:", ml_df.shape)
print(ml_df.head())
print("\nColumns:", list(ml_df.columns)[:15], "...")

#Separate X (features) and y (target)
y = ml_df["status"].astype("string")
X = ml_df.drop(columns=["status"])

# Drop classes with < 2 samples (can't stratify with only 1 sample)
class_counts = y.value_counts()
rare = class_counts[class_counts < 2].index.tolist()
if rare:
    print(f"Dropping rare classes (< 2 samples): {rare}")
    mask = ~y.isin(rare)
    X, y = X.loc[mask], y.loc[mask]

print("X shape:", X.shape)
print("y distribution:\n", y.value_counts(dropna=False))

#Train/test split
from sklearn.model_selection import train_test_split

has_time = "timestamp" in ml_df.columns
print("Has timestamp in ml_ready?", has_time)

if has_time:
    # Time-based split: sort by timestamp, train on first 80%, test on last 20%
    temp = ml_df.copy()
    temp["timestamp"] = pd.to_datetime(temp["timestamp"], errors="coerce")
    temp = temp.sort_values("timestamp")

    y_sorted = temp["status"].astype("string")
    X_sorted = temp.drop(columns=["status"])

    split_idx = int(len(temp) * 0.8)
    X_train, X_test = X_sorted.iloc[:split_idx], X_sorted.iloc[split_idx:]
    y_train, y_test = y_sorted.iloc[:split_idx], y_sorted.iloc[split_idx:]
    print("Split: TIME-BASED")
else:
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )
    print("Split: RANDOM stratified")

print("Train:", X_train.shape, "Test:", X_test.shape)

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
labels = ["error", "ok", "warn"]

# ================================
#  Random Forest
# ================================
# IMPROVEMENT 3: Random Forest is a more powerful algorithm.
# It builds many decision trees and votes on the answer.
# It handles non-linear patterns and feature interactions better.
from sklearn.ensemble import RandomForestClassifier

model_rf = RandomForestClassifier(n_estimators=200, class_weight="balanced", random_state=42)
model_rf.fit(X_train, y_train)  # RF doesn't need scaling
y_pred_rf = model_rf.predict(X_test)

print("\n==========  RandomForest (balanced) ==========")
print("Accuracy:", accuracy_score(y_test, y_pred_rf))
print(classification_report(y_test, y_pred_rf, labels=labels, zero_division=0))

print("\nConfusion matrix (rows=actual, cols=pred), labels:", labels)
print(confusion_matrix(y_test, y_pred_rf, labels=labels))

# Show which features matter most
importances = pd.Series(model_rf.feature_importances_, index=X_train.columns).sort_values(ascending=False)
print("\nTop feature importances:")
print(importances.head(10))

from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=2000)
model.fit(X_train, y_train)

print("✅ Model trained: LogisticRegression")

y_pred = model.predict(X_test)
print("Predictions made:", len(y_pred))

# Accuracy and classification report
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

acc = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print("\nAccuracy:", acc)
print("\nConfusion matrix:\n", cm)

print("\nClassification report:\n")
print(classification_report(y_test, y_pred, zero_division=0))


# reformat confusion matrix with labels for better readability
labels = sorted(y.unique())
cm_df = pd.DataFrame(cm, index=[f"Actual_{l}" for l in labels],
                        columns=[f"Pred_{l}" for l in labels])

print("\nConfusion matrix (labeled):\n")
print(cm_df)

# --- Stage 4 checkpoint explanation helper ---
# Change this if your "danger" class is different
danger_class = "FAIL" if "FAIL" in y.unique() else None

if danger_class:
    # For binary classification: confusion matrix is [[TN, FP],[FN, TP]] if labels=[NEG, POS]
    labels = sorted(y.unique())
    pos = danger_class
    neg = [l for l in labels if l != pos][0]

    cm2 = confusion_matrix(y_test, y_pred, labels=[neg, pos])
    tn, fp, fn, tp = cm2.ravel()

    print("\n✅ Stage 4 checkpoint (plain English):")
    print(f"Most dangerous error is FALSE NEGATIVE: actual {pos} predicted {neg}.")
    print(f"Counts -> TN:{tn} FP:{fp} FN:{fn} TP:{tp}")

    if fn > fp:
        print("Your model is missing real failures more often than it triggers false alarms.")
    elif fp > fn:
        print("Your model triggers false alarms more often than it misses failures.")
    else:
        print("Your model has similar false alarms and missed failures.")
else:
    print("\n✅ Stage 4 checkpoint note:")
    print("Set danger_class manually (e.g., 'FAIL', 'ALERT', 'ERROR') to auto-explain false positives/negatives.")
