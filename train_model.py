import pandas as pd
import joblib

from feature_extraction import extract_features
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

print("Loading Dataset...")

df = pd.read_csv("dataset/phishing.csv")

# ---------------------------------------------------
# OPTIONAL: Use only 100000 rows for faster training
# ---------------------------------------------------

df = df.sample(n=100000, random_state=42)

print("Dataset Loaded Successfully")
print("Total Samples:", len(df))

# ---------------------------------------------------
# Feature Extraction
# ---------------------------------------------------

print("Extracting Features...")

X = []

for url in df["URL"]:
    X.append(extract_features(url))

X = pd.DataFrame(X)

print("Feature Extraction Completed!")

# ---------------------------------------------------
# Convert Labels
# ---------------------------------------------------

y = df["Label"].map({
    "good": 0,
    "bad": 1
})

# ---------------------------------------------------
# Split Dataset
# ---------------------------------------------------

print("Splitting Dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Samples :", len(X_train))
print("Testing Samples  :", len(X_test))

# ---------------------------------------------------
# Train Random Forest
# ---------------------------------------------------

print("Training Random Forest Model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("Training Completed!")

# ---------------------------------------------------
# Prediction
# ---------------------------------------------------

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nAccuracy:", accuracy)

print("\nClassification Report:\n")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:\n")
print(confusion_matrix(y_test, predictions))

# ---------------------------------------------------
# Save Model
# ---------------------------------------------------

joblib.dump(model, "phishing_model.pkl")

print("\nModel Saved Successfully!")