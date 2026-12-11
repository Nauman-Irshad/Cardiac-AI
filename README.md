# CardioTwin Lab

## Explainable and Measurement-Robust Dual-Biomarker Fusion for AI-Assisted Cardiac Assessment

**Demo work by Nauman Irshad Ali Shah** | Independent research prototype | December 2026

[**Live interactive website**](https://nauman-irshad.github.io/Explainable-and-Measurement-Robust-Dual-Biomarker-Fusion-for-AI-Assisted-Cardiac-Assessment/) · [**Executed research notebook**](CardioTwin_Lab.ipynb) · [**Open in Google Colab**](https://colab.research.google.com/github/Nauman-Irshad/Explainable-and-Measurement-Robust-Dual-Biomarker-Fusion-for-AI-Assisted-Cardiac-Assessment/blob/main/CardioTwin_Lab.ipynb)

![Scientific pipeline](outputs/scientific_pipeline.svg)

## Research motivation and completed work

This independent project explores whether **hs-cTnI** and **NT-proBNP** add discriminatory information beyond routine clinical features and how model predictions respond to proportional biomarker measurement bias. The outcome is **self-reported prior myocardial infarction or congestive heart failure**, not acute diagnosis or prospective cardiac risk. The project was developed for research discussion in the context of BM Diagnostics and VRAI Lab, without institutional affiliation or endorsement.

Completed work: acquisition and integration of 14 genuine public survey files; cohort construction and preprocessing; six calibrated model configurations; temporal evaluation; threshold, calibration, subgroup and measurement-bias analyses; local reference-replacement explanations; executed notebook; browser model export and parity verification; responsive interactive website with an illustrative animated test cassette, fictional case presets, live sensitivity chart, real cohort explorer and simultaneous evaluation figures. An editable draw.io scientific architecture is available in `outputs/scientific_pipeline.drawio`. Clinical stock photographs are credited in `web/images/CREDITS.md`. The earlier seven-stage storyboard and literature section are archived, not part of the current website.

## Dataset and features

**CDC National Health and Nutrition Examination Survey (NHANES), 1999–2004** — 14 original public XPT files, stored in `data/raw/`.

| Dataset component | Files / variables | Purpose |
|---|---|---|
| **Demographics (DEMO)** | DEMO, DEMO_B, DEMO_C | Age, survey sex |
| **Medical Conditions (MCQ)** | MCQ, MCQ_B, MCQ_C | MCQ160B, MCQ160E: heart failure or heart attack history |
| **Blood Pressure (BPX)** | BPX, BPX_B, BPX_C | Mean positive systolic and diastolic readings |
| **Body Measures (BMX)** | BMX, BMX_B, BMX_C | BMI |
| **High-sensitivity cardiac troponins (SSTROP_A)** | SSTNIA | Abbott hs-cTnI, ng/L |
| **N-terminal Pro-BNP (SSBNP_A)** | SSBNP | NT-proBNP, pg/mL |

Linked by SEQN; adults aged 20+, valid outcome responses, complete cases, nonnegative biomarker concentrations. **11,379** eligible adults; **676** positive labels. Development (1999–2002): **7,481**, 407 positive. Temporal holdout (2003–2004): **3,898**, 269 positive. This is an unweighted exploratory analysis, not a nationally representative estimate.

## Model methodology

Five logistic regression configurations (clinical only, biomarkers only, clinical + hs-cTnI, clinical + NT-proBNP, full fusion) and one full-fusion random forest (180 trees, minimum leaf size 12). Logistic pipelines use median imputation, log1p biomarker transformation and standardization; the forest uses median imputation. Three-fold stratified sigmoid calibration on development data. All six models evaluated on the same temporal holdout. The web application reproduces the exported three-member calibrated fusion logistic model; formula parity was checked on the full holdout (maximum absolute difference approximately 1.1e-16).

## Actual research results

| Model | AUROC | AUPRC | Brier |
|---|---:|---:|---:|
| Clinical only | 0.8177 | 0.2208 | 0.05833 |
| Biomarkers only | 0.8284 | 0.3326 | 0.05473 |
| Clinical + hs-cTnI | 0.8465 | 0.2902 | 0.05602 |
| Clinical + NT-proBNP | 0.8459 | 0.3541 | 0.05364 |
| **Fusion logistic** | **0.8527** | **0.3557** | **0.05322** |
| **Fusion random forest** | **0.8572** | 0.3443 | 0.05544 |

Fusion logistic vs clinical-only AUROC difference: **+0.03499** (95% paired bootstrap interval 0.02071–0.04878). At threshold 0.50, fusion logistic achieved **93.41% accuracy**, **62.50% precision**, **11.15% recall**, **99.50% specificity**, F1 **0.1893**, balanced accuracy **55.33%** and MCC **0.2449** (TN 3611, FP 18, FN 239, TP 30). Majority-negative baseline accuracy is 93.10%; high overall accuracy should not obscure low recall. Random forest accuracy 92.89%, recall 13.75%, F1 0.2108. AUROC measures discrimination, not classification accuracy.

Joint biomarker perturbations of -10% and +10% yielded AUROC 0.85264 and 0.85282, with mean absolute score changes 0.00415 and 0.00400. This tests one simulated bias mechanism, not real-world assay robustness. Reference-replacement explanations are local score differences, not causal effects or SHAP.

![ROC](outputs/ROC.png)
![Precision recall](outputs/Precision_recall.png)
![Calibration](outputs/Calibration.png)

## Repository and reproducibility

- `CardioTwin_Lab.ipynb`: executed real-data notebook and interactive Colab interface.
- `core.py`: acquisition, preprocessing, modeling and evaluation; `ui.py`: notebook demo.
- `data/raw/`: original CDC data; `data/sources.csv`: provenance.
- `outputs/`: verified study metrics, threshold and subgroup results, plots, scientific architecture.
- `index.html`, `web/`: static dashboard, exported model and current UI assets.
- `export_web_model.py`, `export_evaluation.py`: deterministic model/evaluation exports.
- `test_smoke.py`, `Software_Demo.ipynb`, `demo_outputs/`: software tests and synthetic fixture, not research evidence.
- `.github/workflows/`: automated execution and export.

Run `pip install -r requirements.txt`, then `python test_smoke.py`. Execute the research notebook with Colab Runtime > Run all, or `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 CardioTwin_Lab.ipynb`. Open the hosted dashboard or serve the repository locally with `python -m http.server 8000`. No inference backend is required.

## Research papers and external references

- CDC: [High-sensitivity cardiac troponins (SSTROP_A)](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/SSTROP_A.htm); [N-terminal Pro-BNP (SSBNP_A)](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/SSBNP_A.htm).
- McEvoy et al. [Myocardial Injury Thresholds for 4 High-Sensitivity Troponin Assays in U.S. Adults](https://doi.org/10.1016/j.jacc.2023.03.403), JACC, 2023.
- [Elevated cardiac biomarkers in relatively healthy U.S. adults](https://pmc.ncbi.nlm.nih.gov/articles/PMC11879143/), 2024.
- [NT-proBNP and All-Cause and Cardiovascular Mortality in US Adults: A Prospective Cohort Study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10382006/), 2023.
- Niculescu-Mizil & Caruana. [Predicting Good Probabilities with Supervised Learning](https://doi.org/10.1145/1102351.1102430), ICML, 2005.
- Saito & Rehmsmeier. [The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets](https://doi.org/10.1371/journal.pone.0118432), PLOS ONE, 2015.

Product and interface references reviewed: [BM Diagnostics HeartBeat Test](https://bmdiagnostics.it/elements/heartbeat-test/) and [TestWise](https://bmdiagnostics.it/elements/test-wise/) (dual-biomarker and software concept); [Novarum DX](https://www.novarumdx.com/solutions) and [RARE](https://docs.rare.software/rare-documentation/introduction-to-the-rare-platform-ifu013-04) (mobile assay reading and reporting); [Siemens Atellica VTLi](https://www.siemens-healthineers.com/en-pk/cardiac/cardiac-assays/vtli-hsctni) and [Abbott i-STAT hs-TnI](https://www.globalpointofcare.abbott/us/en/product-details/apoc/istat-hs-tni.html) (point-of-care testing); [Cleerly](https://patients.cleerly.com/) (patient-friendly design inspiration, not equivalent technology). These references are not benchmarks or evidence of partnership.

## Limitations and next steps

Historical, self-reported labels; unweighted complete-case cohort; no external or prospective validation; no proprietary assay data, image-to-concentration calibration or commercial risk algorithm. Inputs are fictional, and the cassette is an illustration only. Future work could evaluate real repeat-measurement errors, calibration across assay types, external cohorts, clinically defined endpoints and prospective performance under appropriate governance. Not a medical device or clinical decision tool.
