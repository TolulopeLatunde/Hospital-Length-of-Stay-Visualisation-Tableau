# Model performance KPI dictionary

Grain: one prediction per evaluation row. Residual = actual minus predicted.

| KPI | Definition | Interpretation |
|---|---|---|
| MAE | Mean absolute residual | Typical absolute error in target units |
| RMSE | Square root of mean squared residual | Penalises large errors |
| Mean residual | Mean actual minus predicted | Positive indicates underprediction on average |
| Underprediction rate | Fraction with actual greater than predicted | Frequency, not magnitude, of underestimation |
| Count | Number of valid evaluation rows | Context for all metrics |

Suggested dashboard: KPI strip, actual versus predicted scatter with identity line, residual histogram, error by actual-stay band and sample count. Group-level analysis requires additional validated fields. Do not infer causality from feature importance.
