# Model Card — A-CUT C6 TOPIQ + KonIQ Cap Policy

## Model Details
- **Model Name**: A-CUT C6 TOPIQ + KonIQ Cap Policy (`acut-c6-topiq-koniq`)
- **Developer**: Gwanjung Kim (A-CUT Mobile Photo Evaluation & Curation Capstone)
- **Architecture**: Piecewise soft-cap rule (`C6`) that caps `TOPIQ-Lite` predictions whenever `KonIQ-Mobile` falls below a safety threshold or diverges by more than a cap margin.
- **Deployment Role**: Evaluated & Rejected Technical IQA Policy (Documented Negative Result)

## Tensor Input / Output Contract
- **Input Contract**: Paired `topiq_score` and `koniq_score` on `[0, 100]` scale
- **Output Contract**: Capped technical score on `[0, 100]` scale
- **Included Model Artifacts**:
  - `Policy layer over `topiq_lite_mixed112_frozen_fp16.tflite` and `koniq_mobile.tflite``

## Intended Use
- Designed for on-device or offline photo quality and aesthetics evaluation within the A-CUT smartphone photo selection pipeline.
- Not intended as an uncalibrated standalone medical, forensic, or safety-critical classifier.

## Limitations & Audit Qualifications
- **Why C6 Was Rejected**: While C6 successfully demoted several overscored hard-FP images (`results/top_demoted_by_c6.csv`), the asymmetric cap compressed high-quality SPAQ scores, inflating MAE (`15.39`) and forfeiting most of TOPIQ's SRCC advantage (`0.7314` vs `0.8069`).
