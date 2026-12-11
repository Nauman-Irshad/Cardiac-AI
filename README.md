# CardioTwin Lab
**Explainable and Measurement-Robust Dual-Biomarker Fusion for AI-Assisted Cardiac Assessment**

Independent research prototype by Nauman Irshad Ali Shah for discussion with BM Diagnostics / VRAI Lab. Not affiliated with BM Diagnostics and not a medical device.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nauman-Irshad/Explainable-and-Measurement-Robust-Dual-Biomarker-Fusion-for-AI-Assisted-Cardiac-Assessment/blob/main/CardioTwin_Lab.ipynb)

## Research question
Do hs-cTnI and NT-proBNP add information beyond age, sex, blood pressure and BMI when classifying self-reported prior myocardial infarction or congestive heart failure? How sensitive are model scores to simulated measurement bias?

## Interactive web dashboard

Open [index.html](index.html) after downloading or cloning the repository (no server required). The browser dashboard displays the verified NHANES results and loads a calibrated logistic model from `web/model-data.js`. The export workflow trains on the committed CDC data and checks formula parity on the full temporal test set before enabling live scoring. The model uses fictional inputs only. To host publicly using GitHub Pages, select Settings → Pages → Deploy from a branch → main / (root).

## Start here
- [Research notebook](CardioTwin_Lab.ipynb): downloads the official public CDC NHANES data, trains six calibrated models, computes evaluation and robustness plots, and launches an interactive UI.
- [Executed software demonstration](Software_Demo.ipynb): saved outputs from a 600-row synthetic fixture; **not clinical evidence**.
- [Dataset manifest](data/sources.csv): every required official XPT file.
- [Software-test metrics](demo_outputs/model_comparison.csv): synthetic only.

Run the research notebook in Colab with Runtime → Run all. Use fictional inputs only. GitHub renders saved notebook outputs but cannot run interactive widgets; use Colab for the live interface.

## Data and methods
CDC NHANES 1999–2004 public data, linked by SEQN. Clinical variables and two lab biomarkers, complete-case adults 20+, 1999–2002 development and 2003–2004 temporal test. Data sources: [troponin](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/SSTROP_A.htm), [NT-proBNP](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/SSBNP_A.htm), [clinical history](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/MCQ.htm). The real-data workflow completed successfully and all 14 original XPT files are now committed in `data/raw/`. Verified study outputs are in `outputs/` and the executed notebook.

## Safety and limitations
The target is historical self-reported disease, not future cardiac risk or acute diagnosis. The image feature only inspects a fictional image's engineering quality; no assay reading. Proprietary TestWise fields, calibration and patient data are unavailable. The analysis is unweighted and exploratory, with complete-case selection and no external validation. No clinical use, patient uploads, or medical decisions.

## Reproducibility
`pip install -r requirements.txt` then `python test_smoke.py`. To execute and save notebook outputs: `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 CardioTwin_Lab.ipynb`.

## Interactive device and cohort explorer
The landing page now includes an explicitly illustrative test cassette that reflects manually entered biomarker values, actual cycle-level CDC counts, fictional reference/comparison presets, live calibrated model scores, and a sensitivity plot. The strip visualization is not a validated image-to-concentration calibration. The official BM Diagnostics device page is linked separately. All inference happens locally in the browser.

## Hardware-to-software workflow explorer
The landing page includes a seven-stage clickable and playable product workflow based on [HeartBeat Test](https://bmdiagnostics.it/elements/heartbeat-test/) and [TestWise](https://bmdiagnostics.it/elements/test-wise/) public documentation. The generic lateral-flow strip cutaway is educational, not a verified BM Diagnostics internal layout. The research prototype accepts manual biomarker values only and does not implement the commercial assay reader or risk model.

## Research positioning and related work
See [LITERATURE_REVIEW.md](LITERATURE_REVIEW.md) and the interactive Literature Review section in `index.html` for 12 selected publications, BM Diagnostics product documentation, research gaps, comparison matrix, and a proposed validation roadmap. This focused narrative review does not claim exhaustive novelty or commercial superiority.
