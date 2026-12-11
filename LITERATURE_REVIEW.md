# Focused literature review and research positioning

Prepared 11 December 2026. Selected public sources; not a systematic or exhaustive review. No clinical-use claim. No direct paper validating the commercial device was identified in the targeted search.

## BM Diagnostics public work

- [HeartBeat Test](https://bmdiagnostics.it/elements/heartbeat-test/): finger-prick point-of-care hs-cTnI and NT-proBNP assay with visible results.
- [TestWise](https://bmdiagnostics.it/elements/test-wise/): smartphone image reading and clinical record fusion for cardiac risk scoring and clinician notifications.

The private model, device-specific calibration, and validation results are not established by the product descriptions. Unknown does not mean absent.

## Relevant publications

### 2019 — Towards the Design of a Machine Learning-based Consumer Healthcare Platform powered by Electronic Health Records and measurement of Lifestyle through Smartphone Data
Ferri, Rosati et al.. [Original record](https://iris.univpm.it/handle/11566/301779).

- Prior work: A consumer healthcare platform design using electronic records and smartphone-derived lifestyle information.
- Scope difference: The repository record does not establish a dual cardiac-assay model or measurement-error experiment.
- Relationship: Our study evaluates numerical cardiac biomarkers and clinical variables with reproducible held-out metrics.

### 2024 — Generalizability and robustness evaluation of attribute-based zero-shot learning
Rossi, Fiorentino, Mancini, Paolanti, Rosati & Zingaretti. [Original record](https://doi.org/10.1016/j.neunet.2024.106278).

- Prior work: Evaluates generalizability and robustness of attribute-based zero-shot learning beyond conventional evaluation.
- Scope difference: The investigated task is zero-shot learning, not clinical biomarker fusion.
- Relationship: We apply a distinct robustness question to measured cardiac variables, using a survey-cycle holdout and simulated proportional bias.

### 2024 — A Multi-Task Deep Learning Approach for the Assessment of COVID-19 in Lung Ultrasound
Fiorentino, Rosati, Federici & Zingaretti. [Original record](https://u-pad.unimc.it/handle/11393/379031).

- Prior work: Multi-task deep learning for lung ultrasound assessment, with segmentation and classification.
- Scope difference: Different imaging modality and clinical target; no directly comparable cardiac benchmark.
- Relationship: Our work uses structured clinical variables and laboratory concentrations rather than ultrasound imagery.

### 2013 — Troponin T and N-terminal pro-B-type natriuretic peptide: a biomarker approach to predict heart failure risk
ARIC study. [Original record](https://pubmed.ncbi.nlm.nih.gov/24036936/).

- Prior work: Examined hs-cTnT and NT-proBNP added to heart-failure risk models in 9,868 participants without existing HF.
- Scope difference: Prospective incident HF and troponin T differ from our historical-label task and troponin I assay.
- Relationship: A same-cohort comparison of hs-cTnI, NT-proBNP and clinical features with calibration and perturbation testing.

### 2016 — Natriuretic Peptide and High-Sensitivity Troponin for Cardiovascular Risk Prediction in Diabetes
ARIC study. [Original record](https://pmc.ncbi.nlm.nih.gov/articles/PMC4839173/).

- Prior work: Adding cardiac biomarkers to conventional risk information improved risk classification in diabetes; reported NRI 0.16 (95% CI 0.07–0.22).
- Scope difference: Diabetes-specific prospective prediction and a different evaluation metric.
- Relationship: An adult survey cohort with six matched model configurations and an interactive explanation interface.

### 2019 — High-sensitivity troponin I and incident coronary events, stroke, heart failure hospitalization, and mortality
ARIC study. [Original record](https://pmc.ncbi.nlm.nih.gov/articles/PMC6546524/).

- Prior work: Evaluated hs-cTnI associations with subsequent cardiovascular outcomes and incremental prediction beyond conventional factors.
- Scope difference: Incident outcomes are not comparable with the current-history label used in CardioTwin.
- Relationship: Explicitly compares single-marker and dual-marker models on the same data split.

### 2023 — High-sensitivity troponins and mortality in the general population
NHANES analysis. [Original record](https://pubmed.ncbi.nlm.nih.gov/37264651/).

- Prior work: Compared three hs-cTnI assays and hs-cTnT in NHANES; assay-specific signals carried distinct mortality information.
- Scope difference: Mortality associations differ from our classification endpoint, and laboratory assays are not interchangeable with a rapid-test device.
- Relationship: Uses the Abbott hs-cTnI variable SSTNIA; future device transfer requires paired assay calibration.

### 2024 — Prognostic Value of Cardiovascular Biomarkers in the Population
Population biomarker consortium. [Original record](https://doi.org/10.1001/jama.2024.5596).

- Prior work: Adding hs-cTnI, NT-proBNP and hs-CRP to standard predictors provided modest ASCVD prediction improvements and stronger gains for some other endpoints.
- Scope difference: Prospective event prediction and a three-biomarker panel are different from our design.
- Relationship: We do not claim novel biomarker fusion; our specific contribution is a transparent, interactive robustness benchmark.

### 2024 — Elevated cardiac biomarkers in relatively healthy U.S. adults
NHANES analysis. [Original record](https://pmc.ncbi.nlm.nih.gov/articles/PMC11879143/).

- Prior work: Investigated hs-cTnI, hs-cTnT and NT-proBNP in 4,544 relatively healthy adults using NHANES 1999–2004 and mortality follow-up.
- Scope difference: Same survey era and overlapping markers, but a different inclusion rule and mortality target.
- Relationship: Uses historical self-reported HF or MI as an exploratory classification target with a distinct complete-case cohort.

### 2022 — Normalizing the Optical Signal Enables Robust Assays with Lateral Flow Biosensors
qLiNE study. [Original record](https://pmc.ncbi.nlm.nih.gov/articles/PMC9161384/).

- Prior work: Uses a smartphone and a reference card for correction of lighting, geometry and color variation; demonstrated on salivary cortisol.
- Scope difference: Not cardiac biomarkers; image-to-concentration calibration is assay-specific.
- Relationship: We simulate downstream numerical bias only; paired device images and laboratory values are needed to study optical error.

### 2023 — A Quantitative Detection Algorithm for Multi-Test Line Lateral Flow Immunoassay Applied in Smartphones
Sensors research. [Original record](https://doi.org/10.3390/s23146401).

- Prior work: Evaluates quantitative smartphone image analysis of multi-line SAA strips under controlled capture conditions.
- Scope difference: SAA strip calibration cannot be transferred to HeartBeat Test without evidence.
- Relationship: Suggests a future collaboration on device-specific optical calibration followed by downstream robustness tests.

### 2026 — An AI-powered smartphone application for universal and standardized reading and interpretation of lateral flow assays
PLOS Global Public Health study. [Original record](https://doi.org/10.1371/journal.pgph.0005817).

- Prior work: Evaluated an AI reader across different lateral-flow test types and capture conditions.
- Scope difference: General analytical reading validation does not establish quantitative cardiac concentration accuracy or clinical utility.
- Relationship: A possible future link to image-based biomarker measurement; current demo uses manual numeric inputs.

## Implemented contribution and limitations

The CDC NHANES study uses Abbott hs-cTnI (SSTNIA; [CDC codebook](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/1999/DataFiles/SSTROP_A.htm)) and NT-proBNP in 11,379 complete-case adults, with development on 1999–2002 (7,481) and held-out 2003–2004 (3,898). Six calibrated model configurations compare clinical-only, biomarker-only, individual markers and fusion. Held-out AUROC: clinical only 0.8177; fusion logistic 0.8527 (+0.0350); fusion RF 0.8572. Brier score for fusion logistic 0.05322. Joint biomarker multiplier 0.9/1.1 produced mean absolute score changes 0.00415/0.00400. These are simulated perturbations, not observed device errors. [Results](outputs/model_comparison.csv), [robustness](outputs/robustness.csv).

The target is self-reported prior MI or congestive HF, not prospective risk. A historical survey holdout does not establish clinical utility. Complete-case selection, unweighted analysis, assay differences, and limited covariates constrain interpretation. Feature replacement differences are not SHAP or causal effects. Biomarker fusion is not itself novel; the contribution is the specific transparent benchmark and interactive demonstration. No claim of superiority over commercial products or other publications is supported.

## Collaboration proposal

Obtain appropriately governed, de-identified paired HeartBeat Test images and reference laboratory values; evaluate phone, illumination and lot variation; fit and validate device-specific calibration; propagate observed measurement uncertainty into downstream models. Define a clinically meaningful prospective endpoint and obtain external validation before clinical use.
