# Hospital length-of-stay | Model performance analytics

I used Tableau to explore where a length-of-stay model overpredicted or underpredicted admission duration. The analysis is a portfolio example for discussing prediction errors in capacity planning.

## Tableau dashboard
![Original Tableau dashboard](Hospital%20Length%20of%20stay%20Visualisation.png.png)

The screenshot shows the original dashboard. The project documentation describes actual-versus-predicted scatter plots, feature analysis and residual distributions. The editable Tableau workbook is unavailable.

## Stakeholder questions
- How large are typical prediction errors?
- Are longer stays systematically underestimated?
- Do errors vary across facilities or patient groups, where reliable group data is available?
- Is the model better than a simple baseline?

## Reproduce the error analysis
The companion prediction project exports actual, predicted and residual values. Run its benchmark, then use the CSV with the analytical script in this repository. See [metric definitions](docs/metric-definitions.md).

```sh
python analyse_predictions.py /path/to/predictions.csv
python -m unittest discover -s tests
```

## Interpretation and governance
Investigate large errors and systematic bias before operational use. Associations are not causal effects. Synthetic benchmark results do not establish clinical performance. Avoid exposing individual patient data. Validate temporal and subgroup performance before any deployment.

## Related work
- [Prediction benchmark](https://github.com/TolulopeLatunde/Predicting-Hospital-Length-of-Stay-Project)
- [Data warehouse](https://github.com/TolulopeLatunde/Scalable-Data-Engineering-of-Hospital-Length-of-Stay)
