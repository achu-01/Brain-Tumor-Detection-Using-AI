
# 🧠 Brain Tumor Detection Using AI with UiPath Automation

## 📌 Overview

This project uses a Convolutional Neural Network (CNN) to classify Brain MRI images into four categories:

- Glioma
- Meningioma
- Pituitary
- No Tumor

A Flask web application allows users to upload MRI images and view predictions with confidence scores.

Additionally, UiPath RPA is integrated to automate the MRI image prediction process. It processes multiple MRI images from an input folder, sends them to the Flask API, retrieves the predictions, and automatically generates a CSV report containing the results.

---

## 🚀 Features

### 🤖 AI-Based Detection
- Upload brain MRI images.
- Predict brain tumor type.
- Display prediction confidence score.
- Classify images into four categories.

### ⚙️ UiPath Automation
- Automatically read MRI images from an input folder.
- Process multiple images without manual uploading.
- Send images to the Flask prediction API.
- Retrieve prediction results.
- Generate a CSV report containing image names, predictions, and confidence scores.

---

## 🛠 Technologies Used

### AI & Backend
- Python
- TensorFlow
- Keras
- Flask
- NumPy

### Frontend
- HTML
- CSS
- Bootstrap

### Automation
- UiPath Studio
- VB.NET
- REST API
- CSV

---

## 📂 Project Structure

```text
Brain_Tumor_Detection_Using_AI/
│
├── app.py
├── train_model.py
├── test_model.py
├── requirements.txt
├── README.md
│
├── model/
│   └── brain_tumor_model.keras
│
├── dataset/
│
├── static/
│
├── templates/
│
└── UiPath_Automation/
    ├── Main.xaml
    └── project.json
```

---

## ▶️ Installation

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the AI Application

Run the Flask application using Python 3.9:

```bash
py -3.9 app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## ⚙️ UiPath Automation Workflow

The UiPath workflow automates the brain tumor prediction process using the Flask API.

### Workflow Steps

1. Place MRI images inside the input folder.
2. Start the Flask application.
3. Open the UiPath project in UiPath Studio.
4. Run the `Main.xaml` workflow.
5. UiPath reads each MRI image from the input folder.
6. Each image is sent to the Flask API for prediction.
7. The API returns the predicted tumor type and confidence score.
8. UiPath collects the results and generates a CSV report.

### Automation Input

```text
E:\Brain_Tumor_Automation\input
```

### Automation Output

```text
E:\Brain_Tumor_Automation\BrainTumor_Results.csv
```

---

## 📊 Sample Automation Output

| Image Name | Prediction | Confidence |
|---|---|---|
| MRI_001.jpg | Glioma | 95.2% |
| MRI_002.jpg | Pituitary | 97.1% |
| MRI_003.jpg | No Tumor | 98.4% |

*Sample results for illustration.*

---

## 🧠 Prediction Classes

- Glioma
- Meningioma
- Pituitary
- No Tumor

---

## 🎯 Project Objective

The main objective of this project is to combine Artificial Intelligence and Robotic Process Automation to simplify brain MRI image classification.

CNN performs the image classification, Flask provides the prediction API, and UiPath automates the processing of multiple MRI images and report generation.

---

## 👩‍💻 Developed By

**Akshaya E**
