 Project Title

PhonePe Transaction Insights Dashboard

1. Overview

This project analyzes digital payment data to extract meaningful insights related to transaction behavior, fraud detection, customer segmentation, and regional performance.

The solution combines:

Data Engineering (ETL)
SQL Analytics
Data Visualization
Machine Learning
2. Problem Statement

With the rapid adoption of digital payments, it is essential to:

Understand transaction trends
Detect fraudulent patterns
Identify high-performing regions
Improve product and marketing strategies
3. Data Pipeline (ETL)
Step 1: Data Extraction
Source: PhonePe Pulse dataset (JSON files)
Extracted using Python (os, json, pandas)
Step 2: Data Transformation
Cleaned and structured into tabular format
Created datasets:
Aggregated Transactions
District-level (Map) data
Pincode-level (Top) data
Insurance data
Step 3: Data Loading
Loaded into PostgreSQL using CSV import
Tables created:
aggregated_transaction
map_transaction
top_pincode
insurance
4. Dashboard & Visualization

Built using Streamlit and Plotly

Key Visualizations:
Payment Category Distribution (Pie Chart)
Transaction Trend Over Time (Line Chart)
District & Pincode Performance (Bar Charts)
Insurance Insights (State-wise comparison)
User Engagement (Transaction count proxy)
5. Machine Learning Implementation
5.1 Fraud Detection

Used Isolation Forest

Detects abnormal transaction patterns
Applied at:
State level
Category level
5.2 Customer Segmentation

Used K-Means Clustering

Groups states based on:
Transaction amount
Transaction count
6. Key Insights
Top Performing Category → (Auto-calculated in dashboard)
High Risk States → States with abnormal transaction patterns
Top Districts & Pincodes → High transaction concentration areas
 User Engagement → Higher transaction count = higher activity
 Insurance Trends → Identifies growth opportunities
7. Business Recommendations
 Product Development
Focus on high-performing payment categories
Enhance features for frequently used services
Marketing Optimization
Target high-engagement states
Run campaigns in low-performing regions
 Fraud Prevention
Monitor high-risk states
Implement stricter validation rules
 8. Future Enhancements
Real-time data integration
Advanced ML models (XGBoost, Deep Learning)
Competitor benchmarking with external data
User-level behavioral analysis
 9. Conclusion

This project demonstrates an end-to-end analytics solution combining data engineering, SQL, visualization, and machine learning to drive business insights.