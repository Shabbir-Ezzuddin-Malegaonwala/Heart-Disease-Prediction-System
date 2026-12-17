# Heart Disease Risk Model

Estimates the chance of heart disease from 13 clinical measurements, using logistic regression.

![Screenshot](docs/screenshot.png)

## Run it

You need Python 3.13.

```bash
pip install -r requirements.txt
python app.py
```

Open http://localhost:5002.

## Accuracy

Average of 5-fold cross-validation, where each record is scored by a model that never saw it:

- Accuracy: 0.851
- ROC AUC: 0.918

This is a learning project, not medical advice. Please see a doctor about any health concern.

## Train it again

```bash
python train.py
```

This reads `data/heart.csv`, prints the scores above and saves `model.joblib`.

## Tests

```bash
pip install pytest
python -m pytest
```

## Files

| File | What it does |
| --- | --- |
| `app.py` | The web page |
| `fields.py` | The questions on the form |
| `train.py` | Trains and scores the model |
| `notebooks/exploration.ipynb` | The first experiments that led to this app |

## Licence

Code: MIT, © 2026 Shabbir Ezzuddin Malegaonwala. The data set is a public one and belongs to its authors.
