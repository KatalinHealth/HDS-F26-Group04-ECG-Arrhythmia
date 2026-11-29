# HDS-F26 — Group 4: ECG Arrhythmia Detection

**Health Data Science (E26) — University of Southern Denmark**  
Instructor: Abdolrahman (Rahman) Peimankar

---

## Group members

- Oliver Dalsgaard
- Sylvester Bredahl Wiig
- Mads Bregndahl Jensen
- Katalin Montserrat Jørgensen

---

## Research question

> **How effectively can we detect Atrial Fibrillation (AFIB) using ECG signal channels and heartbeat interval variability from the MIT-BIH Arrhythmia Database?**

**Sub-questions:**
1. How do signal quality metrics differ between normal heartbeats and AFIB episodes?
2. Can our HRV features reliably separate AFIB windows from normal windows, using the verified rhythm annotations from the MIT-BIH database as ground truth labels?

---

## Background

Atrial Fibrillation (AFIB) is a heart rhythm disorder in which the upper chambers of the heart beat fast and irregularly. While not immediately life-threatening, it significantly increases the risk of stroke and heart failure over time. In an ECG signal, AFIB is primarily characterised by absent P-waves and irregular R–R intervals.

This project is a reproduction/reimplementation of the experimental logic from:

> Pollard, T., Moody, B. E., Lehman, L., Gow, B., Fernandes, C., Xie, C., Johnson, A., Mark, R. G., & Heldt, T. (2026). PhysioNet as a global platform for biomedical research. *Nature Health*. https://doi.org/10.1038/s44360-026-00096-z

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

### Records used

| Record | Description |
|--------|-------------|
| **202** | Target record — contains AFIB and Atrial Flutter (AFL) episodes |
| **100** | Reference record — healthy normal sinus rhythm (NSR) |
| Additional records | 201, 203, 210, 217, 219, 221, 222 (exploration) |

### ECG channel explanation

- **MLII:** Standard limb lead II. Good for detecting R-peaks and calculating inter-beat intervals.
- **V1 (Record 202):** Right-side chest lead — useful for observing atrial activity (P-waves and fibrillatory waves).
- **V5 (Record 100):** Left-side chest lead — used as baseline comparison.

---

## Pipeline overview

```
Data access (wfdb) → Signal quality inspection → Annotation & rhythm tracking
  → 10-second windowing → HRV feature extraction → GroupShuffleSplit
  → Model training → Evaluation (Confusion matrix, ROC/AUC)
```

### 1. Signal quality inspection

Quality metrics computed per window (`basic_quality_metrics`):
- `missing_fraction`, `std`, `amplitude_range`, `derivative_rms`

Used to compare noise levels between records 100 (healthy) and 202 (AFIB).

### 2. Annotation & rhythm labelling

- Heartbeat markers extracted from `.atr` annotation files (`N`, `A`, `V`, etc.)
- Rhythm transitions mapped from `aux_note` (e.g., `(AFIB`, `(AFL`, `(N`) using `get_rhythm_intervals()`
- **Label:** `1` = AFIB window, `0` = Non-AFIB window

### 3. Feature extraction

10-second sliding windows (non-overlapping) over the MLII channel. Five HRV features computed per window:

| Feature | Description |
|---------|-------------|
| `sdnn` | Standard deviation of R–R intervals (ms) |
| `rmssd_s` | Root mean square of successive R–R differences (s) |
| `rr_range` | Range of R–R intervals (max − min) |
| `cv_rr` | Coefficient of variation of R–R intervals |
| `heart_rate` | Mean heart rate (bpm) derived from R–R intervals |

**Dataset size:** 1,584 AFIB windows · 1,296 non-AFIB windows (2,880 total)

### 4. Train/test split

`GroupShuffleSplit` (80/20) with records as groups — ensures no patient-level data leakage between train and test sets.

### 5. Models

| Model | Implementation |
|-------|---------------|
| Logistic Regression | `sklearn.Pipeline` with `StandardScaler` + `LogisticRegression(max_iter=1000)` |
| Decision Tree | `DecisionTreeClassifier(max_depth=3, random_state=42)` |

### 6. Evaluation

- Confusion matrix (displayed with `ConfusionMatrixDisplay`)
- Sensitivity, Specificity, Accuracy, F1-score
- ROC curve and AUC for both models

---

## Repository structure

```
HDS-F26-Group04-ECG-Arrhythmia/
├── Group4_project_file.ipynb        # Main project notebook
├── Group4_physionet_wfdb_exploration.ipynb  # Initial data exploration
├── data/
│   └── README.md                    # Data access instructions (no raw data stored)
└── README.md
```

> **Note:** No raw ECG data is committed to this repository. All data is streamed live from PhysioNet using `wfdb`.

---

## How to run

### Requirements

```bash
pip install wfdb numpy pandas matplotlib neurokit2 scikit-learn
```

### Run the notebook

1. Clone this repository:
   ```bash
   git clone https://github.com/KatalinHealth/HDS-F26-Group04-ECG-Arrhythmia.git
   cd HDS-F26-Group04-ECG-Arrhythmia
   ```
2. Open `Group4_project_file.ipynb` in Jupyter Notebook or VS Code.
3. Run all cells top to bottom. Data is fetched live from PhysioNet — an internet connection is required.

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
| Feature boxplot visualisation | 🔲 In progress (Katalin) |
| Tree feature importance | 🔲 In progress (Sylvester) |
| Docker containerisation | 🔲 Planned |

---

## Academic integrity

External code, packages, and generative AI tools are used in accordance with SDU Proper Academic Practice. All external sources and dependencies are listed above.

---

## License

Dataset: [MIT-BIH Arrhythmia Database](https://physionet.org/content/mitdb/1.0.0/) — Open Database License (PhysioNet).  
Code: MIT License.
