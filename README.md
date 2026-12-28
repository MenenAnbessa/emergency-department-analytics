# Emergency Department Operations Analytics
### Patient-Flow Clustering and Predictive Modeling

**Author:** Menen Tesfaye  
**University:** Johns Hopkins University  
**Program:** Master of Science in Computer Science  
**Course:** EN.605.662 – Data Visualization  
**Completed:** December 2026

## Project Overview

This graduate project explores the application of data analytics, machine learning, and interactive visualization to emergency department (ED) operations.

Inspired by my professional experience in emergency department patient access at M Health Fairview and my academic background in physiology and computer science, this project investigates patient-flow patterns, waiting times, and prolonged emergency department stays.

The analysis uses 10,000 synthetic emergency department encounters from January through March 2026.

## Project Objectives

- Analyze emergency department operational performance.
- Identify patient-flow patterns through unsupervised machine learning.
- Predict emergency department stays exceeding four hours.
- Evaluate and compare classification models.
- Communicate analytical insights through interactive Power BI dashboards.

## Technologies and Skills

| Technology | Application |
|---|---|
| Python | Data processing and machine learning |
| Pandas | Data manipulation and analysis |
| Scikit-learn | Clustering and predictive modeling |
| SQL / SQLite | Database queries and operational analysis |
| Power BI | Interactive dashboards and reporting |
| Machine Learning | Classification and clustering |
| Data Visualization | Analytical storytelling |

## Dataset

The dataset contains 10,000 synthetic emergency department encounters, including variables related to:

- Arrival hour
- Day of the week
- Triage acuity
- Arrival mode
- Waiting time
- Length of stay

[Explore the dataset](ed_encounters.csv)

## Methodology

### 1. SQL and Exploratory Data Analysis

SQL queries were used to summarize emergency department encounters and investigate operational patterns.

[View SQL scripts](analysis.sql)

### 2. Patient-Flow Clustering

K-means clustering was applied to standardized waiting time and length-of-stay variables.

Candidate cluster counts from 2 to 6 were evaluated using silhouette scores.

This analysis identifies retrospective patient-flow patterns rather than predicting clusters at arrival.

![Patient Flow Clustering](clusters.png)

### 3. Cluster Evaluation

Silhouette analysis was used to evaluate cluster separation.

![Silhouette Analysis](silhouette.png)

### 4. Predictive Modeling

Two classification models were developed to predict emergency department stays exceeding 240 minutes:

- Logistic Regression
- Random Forest

Only information available at arrival was used as predictive input to reduce the risk of data leakage.

An 80/20 stratified train-test split was applied with a random state of 42.

### 5. Model Evaluation

Models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- Confusion Matrix

![ROC Curve](roc.png)

[View model performance metrics](model_metrics.csv)

## Interactive Power BI Dashboard

The dashboard consists of four analytical pages:

1. Executive Overview
2. Arrival Patterns
3. Patient Flow Clustering
4. Predictive Modeling

[View the Power BI Dashboard (PDF)](ED_Operations_Analytics_Dashboard.pdf)

[Power BI Project File](ED_Operations_Analytics.pbix)

## Repository Contents

| File | Description |
|---|---|
| analysis.py | Data analysis and machine learning |
| analysis.sql | SQL analytical queries |
| ed_encounters.csv | Synthetic encounter dataset |
| clustered_encounters.csv | Patient-flow cluster assignments |
| cluster_summary.csv | Cluster summaries |
| model_metrics.csv | Model evaluation results |
| test_predictions.csv | Classification predictions |
| requirements.txt | Python dependencies |
| README.txt | Original technical documentation |

## Reproducibility

The original technical documentation describes the Python environment, dependencies, analysis workflow, and Power BI configuration.

[View technical documentation](README.txt)

The repository currently uses a flat file structure. Original script paths may require adjustment before execution.

## Ethical Considerations and Limitations

All patient records are synthetic. No real patient information or protected health information is used.

The results reflect the assumptions of the synthetic data generator and have not been clinically validated.

This project is intended for educational and portfolio purposes, not clinical decision-making.

## About the Author

Menen Tesfaye is a graduate Computer Science student at Johns Hopkins University with a bachelor's degree in Physiology from the University of Minnesota and professional experience in emergency department operations.

Her interests include healthcare technology, artificial intelligence, data science, business intelligence, health informatics, and technology-driven healthcare innovation.
