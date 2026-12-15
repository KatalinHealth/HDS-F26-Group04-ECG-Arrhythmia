## Data

This project uses the MIT-BIH Arrhythmia Database from PhysioNet.

Dataset:
https://physionet.org/content/mitdb/

The data are not included in this repository.

The Python WFDB package is used to access records directly from PhysioNet.

Python example:

import wfdb

record = wfdb.rdrecord("100", pn_dir="mitdb")
