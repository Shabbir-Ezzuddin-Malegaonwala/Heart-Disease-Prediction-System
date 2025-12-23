from flask import Flask, render_template, request
import pandas as pd
import pickle
import os

# Initialize Flask application
app = Flask(__name__)

# Load the trained model
def analyze_heart_risk(patient_data):
    """
    Analyze heart disease risk using trained voting classifier
    
    Args:
        patient_data (DataFrame): Patient health metrics
    
    Returns:
        str: Risk assessment message
    """
    try:
        model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
        voting_classifier = pickle.load(open(model_path, "rb"))

        prediction = voting_classifier.predict(patient_data)[0]

        if prediction == 1:
            return "⚠️ Risk Alert: Based on your health metrics, there's an elevated risk of heart disease. Please consult a healthcare professional for a comprehensive evaluation. 🏥"
        else:
            return "✅ Good News: Your health metrics indicate a lower risk of heart disease. Keep maintaining a healthy lifestyle! 💚"
    
    except Exception as e:
        return f"Error in analysis: {str(e)}"

@app.route("/")
def home():
    """Render the home page"""
    return render_template("home.html")

@app.route("/predict", methods=["POST"])
def assess_risk():
    """Process patient data and return heart disease risk assessment"""
    try:
        # Extract and validate patient health metrics
        patient_metrics = [
            float(request.form["Age"]),
            int(request.form["Gender"]),
            int(request.form["CP_Level"]),
            int(request.form["Trest_BPS_Level"]),
            int(request.form["Cholestrol_Level"]),
            int(request.form["FBS_Level"]),
            int(request.form["Resting_ECG_Levels"]),
            int(request.form["Thalach_Levels"]),
            int(request.form["Exang_Levels"]),
            float(request.form["Old_Peak_History_Recorded"]),
            int(request.form["Slope_Levels"]),
            int(request.form["CA_Levels"]),
            int(request.form["Thal_Levels"])
        ]

        # Create DataFrame with proper column names
        patient_df = pd.DataFrame(
            data=[patient_metrics],
            columns=['Age', 'Gender', 'CP Level', 'Trest BPS Level', 'Cholestrol Level', 'FBS Level',
                    'Resting ECG Levels', 'Thalach Levels', 'Exang Levels', 'Old Peak History Recorded',
                    'Slope Levels', 'CA Levels', 'Thal Levels']
        )

        # Get risk assessment
        result = analyze_heart_risk(patient_df)
        return render_template("display.html", data=result)
    
    except Exception as e:
        error_msg = f"An error occurred during analysis: {str(e)}"
        return render_template("display.html", data=error_msg)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5002)
