import joblib
import pandas as pd
from sklearn.metrics import confusion_matrix, accuracy_score

FEATURE_COLS = ["sdnn", "rmssd_s", "cv_rr", "mean_rr"]
THRESHOLD = 0.30

test = pd.read_csv("test.csv")
X_test = test[FEATURE_COLS]
y_test = test["label"]

models = {
    "Logistic Regression": joblib.load("logistic_regression_model.joblib"),
    "Decision Tree": joblib.load("decision_tree_model.joblib"),
}

for name, model in models.items():
    probabilities = model.predict_proba(X_test)[:, 1]
    predictions = (probabilities >= THRESHOLD).astype(int)

    tn, fp, fn, tp = confusion_matrix(
        y_test, predictions, labels=[0, 1]
    ).ravel()

    sensitivity = tp / (tp + fn) if (tp + fn) else 0.0
    specificity = tn / (tn + fp) if (tn + fp) else 0.0
    accuracy = accuracy_score(y_test, predictions)

    matrix = pd.DataFrame(
        [[tn, fp], [fn, tp]],
        index=["Actual Non-AFIB", "Actual AFIB"],
        columns=["Predicted Non-AFIB", "Predicted AFIB"],
    )

    print(f"\n{name} (threshold={THRESHOLD:.2f})")
    print(matrix)
    print(f"Accuracy:    {accuracy:.3f}")
    print(f"Sensitivity: {sensitivity:.3f}")
    print(f"Specificity: {specificity:.3f}")
    print(f"TN={tn}, FP={fp}, FN={fn}, TP={tp}")
