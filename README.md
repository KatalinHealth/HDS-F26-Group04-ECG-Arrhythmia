# HDS-F26 — Group 4: ECG Arrhythmia Detection

**Health Data Science (E26) — University of Southern Denmark**  
Instructor: Abdolrahman (Rahman) Peimankar

---

## Group members

- Oliver Dalsgaard
- Sylvester Bredahl Wiig
- Mads Bregndahl Jensen
- A. Katalin Montserrat Jørgensen

---

## Research question

> **How effectively can we detect Atrial Fibrillation (AFIB) using ECG signal channels, heartbeat features and rhythm annotations from the MIT-BIH Arrhythmia Database?**

---

## Background

Atrial Fibrillation (AFIB) is a heart rhythm disorder in which the chambers of the heart beat fast and irregularly. While not immediately life-threatening, it significantly increases the risk of stroke and heart failure over time. In an ECG signal, AFIB is primarily characterized by irregular and shorter R–R intervals.

## Citations
### PhysioNet
> Pollard, T., Moody, B. E., Lehman, L., Gow, B., Fernandes, C., Xie, C., Johnson, A., Mark, R. G., & Heldt, T. (2026). PhysioNet as a global platform for biomedical research. *Nature Health*. https://doi.org/10.1038/s44360-026-00096-z

### MIT-BIH Arrhythmia Database
> Moody, G., & Mark, R. (2005). MIT-BIH Arrhythmia Database (version 1.0.0). PhysioNet. RRID:SCR_007345. https://doi.org/10.13026/C2F305

### Original publication
> Moody GB, Mark RG. The impact of the MIT-BIH Arrhythmia Database. IEEE Eng in Med and Biol 20(3):45-50 (May-June 2001). (PMID: 11446209) http://ecg.mit.edu/george/publications/mitdb-embs-2001.pdf

---

## Dataset

| Property | Value |
|----------|-------|
| **Database** | MIT-BIH Arrhythmia Database |
| **Source** | [PhysioNet](https://physionet.org/content/mitdb/1.0.0/) — DOI: [10.13026/C2F305](https://doi.org/10.13026/C2F305) |
| **Access** | Open Access — streamed live via `wfdb` (no raw data committed to this repo) |
| **Sampling frequency** | 360 Hz |
| **Record duration** | ~30 minutes each |
| **ECG channel used** | MLII (Lead II) |

### Records with AFIB annotations

| Record | Description |
|--------|-------------|
| **202** |  Initial inspection |
| 201, 203, 210, 217, 219, 221, 222 | Additional records |

### ECG channel explanation

- **MLII:** Modified limb lead II. Good for detecting R-peaks and calculating inter-beat intervals.
- **V1:** Chest lead — useful for observing atrial activity (P-waves and fibrillatory waves).

---

## Pipeline overview

```
Data access (wfdb) → Signal quality inspection → Annotation & rhythm tracking
  → 10-second windowing with 50% overlap → HR feature extraction → GroupShuffleSplit
  → Model training → Evaluation (Confusion matrix, ROC/AUC)
```

### 1. Signal quality inspection

Quality metrics computed per window (`basic_quality_metrics`):
- `missing_fraction`, `flat_fraction` 


### 2. Annotation & rhythm labelling

- Heartbeat markers extracted from `.atr` annotation files (`N`, `A`, `V`, etc.)
- Rhythm transitions mapped from `aux_note` (e.g., `(AFIB`, `(AFL`, `(N`) using `get_rhythm_intervals()`
- **Label:** `1` = AFIB window, `0` = Non-AFIB window

### 3. Feature extraction

10-second overlapping windows over the MLII channel. Five HR features selected per window:

| Feature | Description |
|---------|-------------|
| `sdnn` | Standard deviation of R–R intervals (ms) |
| `rmssd_s` | Root mean square of successive R–R differences (s) |
| `cv_rr` | Coefficient of variation of R–R intervals |
| `heart_rate` | Mean heart rate (bpm) derived from R–R intervals |

### 4. Train/test split

`GroupShuffleSplit` (80/20) with records as groups - ensures no patient-level data leakage between train and test sets.

### 5. Models

| Model | Implementation |
|-------|---------------|
| Logistic Regression | `sklearn.Pipeline` with `StandardScaler` + `LogisticRegression(class_weight = "balanced", max_iter=1000)` |
| Decision Tree | `DecisionTreeClassifier(class_weight = "balanced", max_depth=3, random_state=42)` |

### 6. Evaluation

- Confusion matrix (displayed with `ConfusionMatrixDisplay`)
- Sensitivity, Specificity and Accuracy
- ROC curve and AUC for both models

---

## Repository structure

```
HDS-F26-Group04-ECG-Arrhythmia/
├── docker_project
│   └── Dockerfile
│   └── README.md
│   └── decision_tree_model.joblib
│   └── logistic_regression_model.joblib
│   └── requirements.txt
│   └── run_project.py
│   └── test.csv
├── Group4_project_file.ipynb        # Main project notebook
├── Group4_physionet_wfdb_exploration.ipynb  # Initial data exploration
├── data/
│   └── README.md                    # Data access instructions (no raw data stored)
└── README.md
```

> **Note:** No raw ECG data is committed to this repository. All data is streamed live from PhysioNet using `wfdb`.

---



## Preprocessing decisions

| Decision | Justification |
|----------|---------------|
| **No additional filtering** | Data is pre-filtered per the original MIT-BIH paper; only R-peak positions are used |
| **No resampling** | All records are already at 360 Hz; records are short (~30 min) |
| **No normalisation** | Only time-based HRV features are used; scale does not affect relative comparisons |

---

## Project status

| Step | Status |
|------|--------|
| Data access & exploration | ✅ Done |
| Signal quality inspection | ✅ Done |
| Annotation & rhythm labelling | ✅ Done |
| HRV feature extraction | ✅ Done |
| GroupShuffleSplit | ✅ Done |
| Logistic Regression | ✅ Done |
| Decision Tree | ✅ Done |
| Confusion matrix & ROC/AUC | ✅ Done |
| Feature boxplot visualisation | ✅ Done |
| Tree feature importance | ✅ Done |
| Docker file | ✅ Done |

Final version 

---
