"""The questions on the form. The same list drives training, checks and the page."""

FIELDS = [
    {
        "name": "Age",
        "label": "Age",
        "kind": "number",
        "min": 18,
        "max": 100,
        "step": 1,
        "default": 54,
    },
    {
        "name": "Gender",
        "label": "Sex",
        "kind": "choice",
        "options": {
            "0": "Female",
            "1": "Male",
        },
        "default": "0",
    },
    {
        "name": "CP Level",
        "label": "Chest pain",
        "kind": "choice",
        "options": {
            "0": "No pain (asymptomatic)",
            "1": "Atypical angina",
            "2": "Non-anginal pain",
            "3": "Typical angina",
        },
        "default": "2",
    },
    {
        "name": "Trest BPS Level",
        "label": "Resting blood pressure (mm Hg)",
        "kind": "number",
        "min": 80,
        "max": 220,
        "step": 1,
        "default": 130,
    },
    {
        "name": "Cholestrol Level",
        "label": "Cholesterol (mg/dl)",
        "kind": "number",
        "min": 100,
        "max": 600,
        "step": 1,
        "default": 240,
    },
    {
        "name": "FBS Level",
        "label": "Fasting blood sugar over 120 mg/dl",
        "kind": "choice",
        "options": {
            "0": "No",
            "1": "Yes",
        },
        "default": "0",
    },
    {
        "name": "Resting ECG Levels",
        "label": "Resting ECG",
        "kind": "choice",
        "options": {
            "0": "Left ventricular hypertrophy",
            "1": "Normal",
            "2": "ST-T wave change",
        },
        "default": "1",
    },
    {
        "name": "Thalach Levels",
        "label": "Highest heart rate reached",
        "kind": "number",
        "min": 60,
        "max": 220,
        "step": 1,
        "default": 150,
    },
    {
        "name": "Exang Levels",
        "label": "Chest pain during exercise",
        "kind": "choice",
        "options": {
            "0": "No",
            "1": "Yes",
        },
        "default": "0",
    },
    {
        "name": "Old Peak History Recorded",
        "label": "ST depression after exercise",
        "kind": "number",
        "min": 0,
        "max": 7,
        "step": 0.1,
        "default": 1,
    },
    {
        "name": "Slope Levels",
        "label": "ST slope at peak exercise",
        "kind": "choice",
        "options": {
            "0": "Down",
            "1": "Flat",
            "2": "Up",
        },
        "default": "2",
    },
    {
        "name": "CA Levels",
        "label": "Major vessels seen on scan",
        "kind": "choice",
        "options": {
            "0": "0",
            "1": "1",
            "2": "2",
            "3": "3",
        },
        "default": "0",
    },
    {
        "name": "Thal Levels",
        "label": "Thallium test",
        "kind": "choice",
        "options": {
            "1": "Fixed defect",
            "2": "Normal",
            "3": "Reversible defect",
        },
        "default": "2",
    },
]

COLUMNS = [field["name"] for field in FIELDS]
CHOICES = [field["name"] for field in FIELDS if field["kind"] == "choice"]
NUMBERS = [field["name"] for field in FIELDS if field["kind"] == "number"]
