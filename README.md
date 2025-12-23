# Heart Disease Prediction System

## 🏥 Project Overview
An intelligent health assessment tool that predicts the risk of heart disease using machine learning algorithms based on various health metrics and patient information.

## ✨ Key Features
- **Advanced ML Model**: Voting Classifier combining multiple algorithms
- **Comprehensive Health Metrics**: 13 different health parameters
- **Web-based Interface**: Easy-to-use Flask application
- **Instant Risk Assessment**: Real-time prediction with detailed feedback

## 🔬 Health Parameters Analyzed
1. Age
2. Gender
3. Chest Pain (CP) Level
4. Resting Blood Pressure (Trest BPS)
5. Cholesterol Level
6. Fasting Blood Sugar (FBS)
7. Resting ECG Results
8. Maximum Heart Rate (Thalach)
9. Exercise Induced Angina (Exang)
10. ST Depression (Old Peak)
11. Slope of Peak Exercise ST Segment
12. Number of Major Vessels (CA)
13. Thalassemia (Thal)

## 🛠️ Technical Stack
- **Language**: Python 3.x
- **Web Framework**: Flask
- **ML Libraries**: Scikit-learn, Pandas, NumPy
- **Model**: Ensemble Voting Classifier
- **Visualization**: Matplotlib, Seaborn

## 📊 Machine Learning Approach
- **Ensemble Method**: Voting Classifier
- **Base Models**: Logistic Regression, SVM, KNN, Decision Tree, Random Forest, Gradient Boosting
- **Data Processing**: StandardScaler, Feature Engineering
- **Evaluation Metrics**: Accuracy, Precision, Recall, F1-Score

## 🚀 Getting Started

### Installation
```bash
# Clone the repository
git clone <repository-url>

# Install dependencies
pip install -r requirements.txt
```

### Running the Application
```bash
python app.py
```
Access at: `http://localhost:5002`

## 📁 File Structure
```
├── app.py                  # Flask web application
├── templates/
│   ├── home.html          # Input form interface
│   └── display.html       # Prediction results
├── model.pkl              # Trained voting classifier
├── heart.csv              # Training dataset
└── Untitled.ipynb         # Model development notebook
```

## 🎯 How to Use
1. Navigate to the web interface
2. Enter your health metrics:
   - Basic information (age, gender)
   - Clinical measurements (BP, cholesterol, etc.)
   - Test results (ECG, heart rate, etc.)
3. Submit the form
4. Receive instant risk assessment

## ⚕️ Medical Disclaimer
**IMPORTANT**: This tool is for educational purposes only and should NOT be used for medical diagnosis. Always consult qualified healthcare professionals for medical advice and treatment decisions.

## 📈 Model Insights
- Trained on comprehensive heart disease dataset
- Multiple algorithm comparison for best performance
- Grid search hyperparameter tuning
- Cross-validation for robust performance

## 🔐 Privacy & Security
- No data is stored permanently
- All predictions are processed in real-time
- Patient privacy is maintained

## 👨‍💻 Development
This project demonstrates:
- End-to-end ML pipeline development
- Ensemble learning techniques
- Web application deployment
- Healthcare data analysis

## 📝 License
MIT License

---
**Reminder**: This is a demonstration project for learning purposes. For actual health concerns, please consult medical professionals.
