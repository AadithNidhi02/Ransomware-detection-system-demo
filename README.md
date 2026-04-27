# Ransomware Behavior Analysis Model

## Overview
This project detects suspicious file-encryption behavior using machine learning.  
It classifies process activity as either **benign** or **ransomware-like**.

## Features Used
- Files modified per minute
- Files renamed per minute
- Entropy increase
- Percent files changed
- Encryption API calls

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Random Forest Classifier

## How It Works
1. A dataset of normal and ransomware-like behavior is loaded.
2. The model learns patterns from the feature values.
3. A new process behavior is entered.
4. The model predicts whether it is benign or suspicious.

## How to Run
Install dependencies:
```bash
pip install -r requirements.txt
python ransomware_model.py