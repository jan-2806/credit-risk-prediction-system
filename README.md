# AI Credit Risk Engine

## Project Overview

The AI Credit Risk Engine is a machine learning-based application designed to assist in evaluating loan applications. It predicts the likelihood of default based on applicant financial data and provides a data-driven recommendation for loan approval or rejection.

This project demonstrates how predictive modeling can be applied in financial systems to improve decision-making consistency, reduce manual effort, and support risk assessment processes.

---

## Objectives

* Build an end-to-end machine learning pipeline for credit risk evaluation
* Perform data preprocessing and feature engineering on financial data 
* Train and deploy a classification model for loan decision prediction
* Develop an interactive interface for real-time predictions

---

## Key Features

* Loan approval prediction based on applicant data
* Probability-based risk scoring
* Feature engineering using financial indicators such as:
  * Loan-to-income ratio
  * Asset-to-loan ratio
  * Income per dependent
* Scaled and aligned feature pipeline for consistent predictions
* Interactive web interface built with Streamlit

---

## Technology Stack

* Python
* Pandas and NumPy for data processing
* Scikit-learn for model training and evaluation
* Streamlit for building the user interface

---

## Methodology

### Data Preprocessing

* Handling missing values
* Encoding categorical variables
* Aligning feature columns with the training dataset

### Feature Engineering

Derived features include:

* Loan-to-income ratio
* Total asset value
* Asset-to-loan ratio
* Income per dependent

### Model Prediction

* Input data is transformed using the saved scaler
* The trained model generates a prediction and probability score
* Output includes both classification and risk level interpretation

---

## Running the Application

1. Clone the repository

   ```
   git clone <repository-link>
   ```

2. Navigate to the project directory

   ```
   cd credit-risk-engine
   ```

3. Install dependencies

   ```
   pip install -r requirements.txt
   ```

4. Run the application

   ```
   streamlit run app.py
   ```

---

## Results

The application provides:

* Loan approval or rejection decision
* Probability of default
* Risk categorization based on the predicted probability

---

## Learning Outcomes

* Developed a complete machine learning workflow from data preprocessing to deployment
* Applied feature engineering techniques to financial datasets
* Implemented model persistence using pickle
* Built an interactive interface for real-time predictions
* Structured a project suitable for practical and industry-oriented applications

---

## Future Enhancements

* Integration with larger and more diverse financial datasets
* Improvement in model performance using advanced algorithms
* Deployment on cloud platforms for public access
* Addition of user authentication and data storage features

---

## Conclusion

This project provides a practical implementation of a credit risk evaluation system using machine learning. It highlights the importance of data preprocessing, feature engineering, and consistent pipelines in building reliable predictive systems for real-world applications.
