import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

df = pd.read_csv("datasets/grievance_data_preprocessed.csv")

text_col = "Cleaned_Text" if "Cleaned_Text" in df.columns else "Text"
target_col = "Category" if "Category" in df.columns else df.columns[0]

df = df.dropna(subset=[text_col, target_col])
X = df[text_col].astype(str)
y = df[target_col].astype(str)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

vectorizer = TfidfVectorizer(max_features=3000, ngram_range=(1, 2))
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = LogisticRegression(max_iter=1000)
model.fit(X_train_vec, y_train)

y_pred = model.predict(X_test_vec)
probs = model.predict_proba(X_test_vec)
max_probs = probs.max(axis=1)

print("=== MODEL EVALUATION METRICS ===")
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}\n")
print("Classification Report:\n", classification_report(y_test, y_pred, zero_division=0))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

results_df = pd.DataFrame({
    "Complaint_Text": X_test.values,
    "Actual_Category": y_test.values,
    "Predicted_Category": y_pred,
    "Confidence": max_probs
})

# Human-review decision rule (< 70% confidence)
results_df["Decision_Status"] = results_df["Confidence"].apply(
    lambda c: "Auto-Route to Department" if c >= 0.70 else "Flag for Human Review"
)

print("\n=== HUMAN-REVIEW DECISION SUMMARY ===")
print(results_df["Decision_Status"].value_counts())

errors = results_df[results_df["Actual_Category"] != results_df["Predicted_Category"]]
print("\n=== SAMPLE ERROR ANALYSIS (MISCLASSIFIED) ===")
print(errors.head(5).to_string(index=False))

os.makedirs("ml_model/output", exist_ok=True)
results_df.to_csv("ml_model/output/grievance_predictions_with_review.csv", index=False)
joblib.dump(model, "ml_model/output/grievance_classifier.pkl")
joblib.dump(vectorizer, "ml_model/output/tfidf_vectorizer.pkl")
print("\nModel and predictions saved in ml_model/output/")
