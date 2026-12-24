# Kidney disease prediction

<picture><source media="(prefers-color-scheme: dark)" srcset="../assets/dark/card-ckd.svg"><img src="../assets/light/card-ckd.svg" width="520" alt="The same neural network on a PC and a Raspberry Pi"></picture>

Can a medical model run on a tiny, cheap computer? I trained models on 400 patient records, then compared a PC with a Raspberry Pi on accuracy, runtime and memory.

| Model | Result |
|---|---:|
| Logistic regression, accuracy | 87% |
| Logistic regression, ROC-AUC | 0.91 |
| Neural network on a PC, accuracy | 87% |
| Neural network on a Raspberry Pi, accuracy | 89% |

- Filled in missing clinical values, encoded categories and normalized the numbers before training.
- Compared logistic regression, a decision tree and a neural network.
- Serum creatinine and blood pressure mattered most to the predictions.

This was a course project, not a medical tool.

[Read the report](https://github.com/nahian-sajid/nahianport/blob/main/public/projects/chronic-kidney-disease/CME465-IEEE-Report.pdf) · [Open the notebook](https://github.com/nahian-sajid/nahianport/blob/main/public/projects/chronic-kidney-disease/Predictive-Analysis-Chronic-Kidney-Disease.ipynb)

[Back to my profile](https://github.com/nahian-sajid)
