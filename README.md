# College_pred<img width="1862" height="860" alt="Screenshot 2025-11-12 094424" src="https://github.com/user-attachments/assets/0fdcce1b-b1af-4861-bb6d-15744fb3bb7a" />
<img width="1904" height="892" alt="Screenshot 2025-11-12 094437" src="https://github.com/user-attachments/assets/b36b6ed6-5d4f-441a-bda4-02feea719468" />
<img width="1889" height="925" alt="Screenshot 2025-11-12 094601" src="https://github.com/user-attachments/assets/3c814fa0-9241-4ccd-9e37-00fd124f018d" />
<img width="1889" height="902" alt="Screenshot 2025-11-12 094613" src="https://github.com/user-attachments/assets/e907f351-a4d7-4135-9a22-93f94612c90c" />
College Admission Predictor (KCET Based)
Overview

College Admission Predictor is a machine learning-based system designed to estimate a student's probability of securing admission into engineering colleges based on KCET rank and academic indicators.

The objective of this project is to assist students in understanding their admission possibilities by analyzing historical admission patterns and applying predictive modeling techniques.

The current implementation focuses specifically on KCET-based admission prediction, with plans to extend the system to support additional competitive examinations such as JEE, NEET, and COMEDK.

This project demonstrates a complete data science and machine learning pipeline, including data preprocessing, model development, evaluation, and prediction.

Problem Statement

Students applying through entrance examinations often struggle to estimate their chances of admission to different colleges. The admission process involves multiple variables such as ranks, cutoff trends, and academic performance.

This project aims to build a predictive model that analyzes these factors and provides a data-driven estimation of admission probability, helping students make more informed decisions during the counseling process.

Key Features

KCET-based college admission prediction

End-to-end machine learning pipeline

Data preprocessing and feature engineering

Multiple regression models for performance comparison

Model evaluation using standard metrics

Structured and scalable project architecture

Extensible framework for additional entrance exams

Machine Learning Pipeline

The project follows a standard machine learning workflow:

Data Collection
Historical admission and ranking data are collected and organized for analysis.

Data Preprocessing

Handling missing values

Feature normalization

Data cleaning

Feature Selection
Identification of important predictors affecting admission probability.

Model Training
Multiple machine learning algorithms are trained and compared.

Model Evaluation
Performance is measured using statistical evaluation metrics.

Prediction System
The trained model is used to generate admission probability predictions.

Input Parameters

The model considers the following attributes for prediction.

Feature	Description
KCET Rank	Rank obtained in KCET examination
College Cutoff	Historical cutoff rank for the college
Category	Reservation category of the student
Branch Preference	Engineering branch selected
Academic Score	Previous academic performance

These parameters are processed and fed into the trained machine learning model to estimate the likelihood of admission.

Models Used

The following machine learning algorithms were evaluated during development:

Linear Regression

Decision Tree Regressor

Random Forest Regressor

Extra Trees Regressor

The models were compared based on predictive performance and generalization capability.

Evaluation Metrics

Model performance is evaluated using the following metrics:

R² Score

Mean Squared Error (MSE)

Model Accuracy Comparison

These metrics help determine the most effective model for prediction.

Technology Stack

Programming Language

Python

Libraries and Frameworks

Pandas

NumPy

Scikit-learn

Matplotlib

Seaborn

Development Environment

Jupyter Notebook

Google Colab

Version Control

Git and GitHub

Installation

Clone the repository:

git clone https://github.com/anushakdc75/College_pred.git

Navigate to the project directory:

cd College_pred

Install dependencies:

pip install -r requirements.txt
Running the Project

Run the application:

python app.py

Or open the project notebook:

jupyter notebook
Example Prediction

Example input:

KCET Rank: 12000
College Cutoff Rank: 15000
Category: General
Branch: Computer Science
Academic Score: 90

Example output:

Predicted Admission Probability: 0.76

This indicates a 76 percent probability of admission based on historical trends and model predictions.

Future Scope

The current version focuses on KCET-based predictions. The system is designed to be extensible and will be expanded in the future to support additional entrance examinations and admission systems.

Planned improvements include:

Integration of additional entrance exams (JEE, NEET, COMEDK)

Development of a web-based user interface

Real-time admission trend visualization

Larger training datasets for improved prediction accuracy

Cloud deployment for public accessibility

AI-driven recommendation system for college and branch selection
