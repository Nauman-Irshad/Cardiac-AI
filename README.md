# CardioTwin Lab
**Explainable and Measurement-Robust Dual-Biomarker Fusion for AI-Assisted Cardiac Assessment**

Independent research prototype by Nauman Irshad Ali Shah for discussion with BM Diagnostics / VRAI Lab. Not affiliated with BM Diagnostics and not a medical device.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nauman-Irshad/Explainable-and-Measurement-Robust-Dual-Biomarker-Fusion-for-AI-Assisted-Cardiac-Assessment/blob/main/CardioTwin_Lab.ipynb)

## Research question
Do hs-cTnI and NT-proBNP add information beyond age, sex, blood pressure and BMI when classifying self-reported prior myocardial infarction or congestive heart failure? How sensitive are model scores to simulated measurement bias?

## Start here
- [Research notebook](CardioTwin_Lab.ipynb): downloads the official public CDC NHANES data, trains six calibrated models, computes evaluation and robustness plots, and launches an interactive UI.
- [Executed software demonstration](Software_Demo.ipynb): saved outputs from a 600-row synthetic fixture; **not clinical evidence**.
- [Dataset manifest](data/sources.csv): every required official XPT file.
- [Software-test metrics](demo_outputs/model_comparison.csv): synthetic only.

Run the research notebook in Colab with Runtime → Run all. Use fictional inputs only. GitHub renders saved notebook outputs but cannot run interactive widgets; use Colab for the live interface.

## Data and methods
CDC NHANES 1999–2004 public data, linked by SEQN. Clinical variables and two lab biomarkers, complete-case adults 20+, 1999–2002 development and 2003–2004 temporal test. Data sources: [troponin](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/SSTROP_A.htm), [NT-proBNP](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/SSBNP_A.htm), [clinical history](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/MCQ.htm). Data files download from CDC; the initial commit does not contain the real XPT files because network access to CDC was unavailable in the build environment. No real-data performance is claimed until execution.

## Safety and limitations
The target is historical self-reported disease, not future cardiac risk or acute diagnosis. The image feature only inspects a fictional image's engineering quality; no assay reading. Proprietary TestWise fields, calibration and patient data are unavailable. The analysis is unweighted and exploratory, with complete-case selection and no external validation. No clinical use, patient uploads, or medical decisions.

## Reproducibility
`pip install -r requirements.txt` then `python test_smoke.py`. To execute and save notebook outputs: `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 CardioTwin_Lab.ipynb`.
