# Group 4 – AFIB model evaluation

This Docker project evaluates the trained Logistic Regression and Decision Tree models
on the held-out test data exported from the project notebook.

The models use these input features:
- sdnn
- rmssd_s
- cv_rr
- mean_rr

## Build and run

Open PowerShell in this `docker_project` folder and run:

    docker build -t group4-afib .
    docker run --rm group4-afib

The program prints a confusion matrix, accuracy, sensitivity and specificity for each model.

## Expected Outcome

Both models are evaluated using a classification threshold of 0.30. The confusion matrices below show the actual and predicted classifications for non-AFIB (0) and AFIB (1) ECG windows.

### Logistic Regression (threshold = 0.30)

**Confusion Matrix**

| Actual / Predicted | Non-AFIB (0) | AFIB (1) |
|:---|---:|---:|
| **Non-AFIB (0)** | 286 (TN) | 21 (FP) |
| **AFIB (1)** | 65 (FN) | 348 (TP) |

**Performance Metrics**

| Metric | Value |
|:---|---:|
| Accuracy | 0.881 |
| Sensitivity | 0.843 |
| Specificity | 0.932 |

### Decision Tree (threshold = 0.30)

**Confusion Matrix**

| Actual / Predicted | Non-AFIB (0) | AFIB (1) |
|:---|---:|---:|
| **Non-AFIB (0)** | 288 (TN) | 19 (FP) |
| **AFIB (1)** | 105 (FN) | 308 (TP) |

**Performance Metrics**

| Metric | Value |
|:---|---:|
| Accuracy | 0.828 |
| Sensitivity | 0.746 |
| Specificity | 0.938 |
