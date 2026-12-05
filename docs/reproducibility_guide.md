# Reproducibility Guide

Follow these steps to reproduce all evaluation metrics, temporal validation tables, comparative model benchmarks, and 300 DPI research figures.

## 1. Environment Requirements
- **Python:** 3.10+ (tested on Python 3.12 with `scikit-learn==1.7.2`, `pandas`, `numpy`, `openpyxl`, `matplotlib==3.10.6`, `seaborn==0.13.2`).
- **Dataset:** `bengaluru_pollution_5years.xlsx` (must remain unmodified in repository root).
- **Model:** `rf_aqi_model.pkl` (serialized `RandomForestRegressor` in repository root).

## 2. Reproduce All Experiments
Run from the repository root (`environmental_pollution_system/`):

```bash
# Phase 2: Evaluate existing rf_aqi_model.pkl (12 metrics, residuals, feature importance, 5-fold TS-CV)
python ml_pipeline/evaluate_model.py

# Phase 3: Run chronological & multi-horizon (4-day and 7-day) temporal validation
python ml_pipeline/temporal_validation.py

# Phase 5: Run comparative experiments (RF, Regularized RF, Gradient Boosting, Decision Tree, Linear Regression)
python ml_pipeline/comparative_models.py

# Phase 4: Generate all 10 publication-quality (300 DPI) figures in docs/research_figures/
python ml_pipeline/generate_research_figures.py
```

## 3. Generated Artifacts
- `docs/research_results/model_evaluation.json`
- `docs/research_results/actual_vs_predicted.csv`
- `docs/research_results/feature_importance.csv`
- `docs/research_results/temporal_validation.json`
- `docs/research_results/horizon_forecast_sample.csv`
- `docs/research_results/comparative_models.json` & `.csv`
- `docs/research_figures/01_*.png` through `10_*.png`
