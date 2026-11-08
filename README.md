# Project Title

## Health Data Science — Fall 2026

### Group members
- Oliver Dalsgaard
- Sylvester Bredahl Wiig
- Mads Bregndahl Jensen
- Katalin Montserrat Jørgensen

## Project description
In this project we will investigate how to identify Atrial fibrillation. It is a heart rhythm disorder characterized by a fast, chaotic, and irregular heartbeat. Atrial fibrillation is generally not immediately life-threatening, but it significantly increases the risk of stroke (blood clots created in the heart travelling to the brain) and heart failure from overwork and weakening of the heart muscle over time.

## New project Description
In this project, we investigate how to identify Atrial Fibrillation (AFIB) using EKG signal analysis
AFIB is a heart rhythm disorder where the upper chambers of the heart beat fast and irregularly. While not immediately life-threatening, iit greatly increases the risk of stroke and heart failure over time.
In an EKG signal, AFIB is mainly characterized by Missing P-waves and irregular timing between heartbeats.

## Research question
**Main Question:** How effectively can we detect Atrial Fibrillation (AFIB) using EKG signal channels and heartbeat interval variability from the MIT-BIH Arrhytmia Database?

**Sub-questions**
1. How do signal quality metrics differ between normal heartbeats and AFIB episodes?
2. Can we reliably identify the exanxt moments when a rhythm changes using sliding temporal windows?

### Dataset overview
- **Database:** MIT-BIH Arrhythmia database ([PhysioNet])(https://physionet.org/content/mitdb/1.0.0/)
- **Data access:** Streamed live using the python pakage `wfdb`.
- **Sampling Frequency:** 360 Hz

### Records used
- **Record 202** Target record containing AFIB and Atrial flutter episodes.
- **Record 100** Reference record from a healthy person

### EKG Channels Explanation
- **MLII:** Measures overall heartbeat rhythm. Good for detecting peak heartbeats (R-peaks) and calculating time between beats.
- **V1 / V5 (Chest Leads):** 
  - **V1 (Record 202):** Placed on the right side of the chest. Great for looking directly at atrial activity (P-waves and fibrillatory waves).
  - **V5 (Record 100):** Placed on the side of the chest for baseline comparison.


We have built a Python pipeline (`wfdb`, `pandas`, `numpy`, `matplotlib`) to analyze the data:

1. **Signal Quality Inspection (Mads & Oliver):**
   - Created a data manifest to ensure correct sampling rate (360 Hz) and clean data streams.
   - Built audit metrics (`missing_fraction`, `std`, `amplitude_range`, `derivative_rms`) to compare signal noise between healthy (`100`) and unhealthy (`202`) records.

2. **Annotation & Rhythm Tracking (Sylvester):**
   - Extracted heartbeat markers (e.g., `N` for normal beat, `A` for atrial premature beat, `V` for ventricular beat).
   - Mapped rhythm transition notes from `aux_note` (e.g., `(AFIB`, `(AFL`, `(N`).

3. **Time-Window Analysis:**
   - EKG signals change over time. We calculate intervals between heartbeats ($\Delta t$) in smaller **sliding time windows** (e.g., 10–30 seconds) to catch short AFIB episodes.


## References
- **Original Paper:** Pollard et al. (2026). *PhysioNet as a global platform for biomedical research*. Nature Health. [DOI: 10.1038/s44360-026-00096-z](https://doi.org/10.1038/s44360-026-00096-z)
- **PhysioNet Resource:** [DOI: 10.13026/C2F305](https://doi.org/10.13026/C2F305)



## Mulig slet herfra
## Original paper
Pollard, T., Moody, B. E., Lehman, L., Gow, B., Fernandes, C., Xie, C., Johnson, A., Mark, R. G., & Heldt, T. (2026). PhysioNet as a global platform for biomedical research. Nature Health. https://doi.org/10.1038/s44360-026-00096-z. Available from: https://rdcu.be/faatM  

## Physionet
https://doi.org/10.13026/C2F305

## Dataset
Dataset name: MIT-BIH Arrhythmia Database  
PhysioNet URL: https://physionet.org/content/mitdb/1.0.0/  
Access type: Open access
Data is streamed live using wfdb

## Project status
Work in progress.
