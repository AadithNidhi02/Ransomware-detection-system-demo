import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
data = pd.read_csv("dataset.csv")

# Features and labels
X = data[[
    "files_modified_per_minute",
    "files_renamed_per_minute",
    "entropy_increase",
    "percent_files_changed",
    "encryption_api_calls"
]]
y = data["label"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Create and train model
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy:.2f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Interactive prediction
while True:
    print("\nEnter behavior values for a process:")
    print("Type 'exit' anytime to quit.")

    value = input("Files modified per minute: ")
    if value.lower() == "exit":
        break
    files_modified = float(value)

    value = input("Files renamed per minute: ")
    if value.lower() == "exit":
        break
    files_renamed = float(value)

    value = input("Entropy increase (example 0.75): ")
    if value.lower() == "exit":
        break
    entropy_increase = float(value)

    value = input("Percent files changed: ")
    if value.lower() == "exit":
        break
    percent_files_changed = float(value)

    value = input("Encryption API calls: ")
    if value.lower() == "exit":
        break
    encryption_api_calls = float(value)

    sample = pd.DataFrame([{
        "files_modified_per_minute": files_modified,
        "files_renamed_per_minute": files_renamed,
        "entropy_increase": entropy_increase,
        "percent_files_changed": percent_files_changed,
        "encryption_api_calls": encryption_api_calls
    }])

    prediction = model.predict(sample)[0]
    probability = max(model.predict_proba(sample)[0]) * 100

    print(f"Prediction: {prediction.upper()} ({probability:.2f}% confidence)")