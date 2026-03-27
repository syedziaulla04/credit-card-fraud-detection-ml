💳 Fraud Detection in Credit Card Transactions
📌 Overview

This project focuses on detecting fraudulent credit card transactions using machine learning techniques. Due to the highly imbalanced nature of financial transaction data, both anomaly detection and supervised learning approaches are used to achieve accurate predictions.

The system is designed to identify suspicious transactions and classify them as Fraud or Normal with a probability score.

🎯 Objective
Detect fraudulent transactions in real-time
Handle imbalanced datasets effectively
Compare anomaly detection and classification models
Build a deployable prediction system
🛠️ Tech Stack
Python
Pandas & NumPy
Scikit-learn
XGBoost
Matplotlib & Seaborn
Joblib
📂 Project Structure
fraud-detection-creditcard
│
├── data
│   └── creditcard.csv
│
├── notebooks
│   └── fraud_detection.ipynb
│
├── models
│   ├── xgboost_model.pkl
│   └── scaler.pkl
│
├── app
│   └── app.py
│
├── requirements.txt
├── README.md
⚙️ Features

✅ Data preprocessing and feature scaling
✅ Handling class imbalance using scale_pos_weight
✅ Anomaly detection using:

Isolation Forest
Local Outlier Factor

✅ Supervised learning using:

XGBoost Classifier

✅ Model evaluation:

Confusion Matrix
ROC Curve
Classification Report

✅ Prediction system:

Accepts 30 input features
Outputs Fraud/Normal with probability
📊 Model Performance
Accuracy: ~100%
Fraud Detection (Recall): ~84%
Precision (Fraud): ~84%
ROC-AUC Score: High (near 1.0)

Note: Due to extreme class imbalance, accuracy alone is not a reliable metric.

🚀 How to Run
1️⃣ Clone the repository
git clone https://github.com/your-username/fraud-detection-creditcard.git
cd fraud-detection-creditcard
2️⃣ Install dependencies
pip install -r requirements.txt
3️⃣ Run Jupyter Notebook
jupyter notebook notebooks/fraud_detection.ipynb
4️⃣ Run the Web App (Flask/Streamlit)
cd app
python app.py
🔍 Example Prediction
label, prob = predict_transaction(input_features)
print(label, prob)

Output:

Fraud | Probability: 0.98
⚠️ Important Note
The model expects exactly 30 input features
Input features must match the same format and distribution as the training dataset
Random/manual values may lead to incorrect predictions
📈 Future Improvements
Implement SMOTE for better fraud detection
Improve recall for fraud class
Deploy using Streamlit Cloud / AWS / Render
Add real-time transaction API
Enhance UI for better user interaction
🤝 Contribution

Contributions are welcome! Feel free to fork the repository and submit a pull request.

📜 License

This project is for educational purposes.

👨‍💻 Author

Syed Ziaulla Hussaini