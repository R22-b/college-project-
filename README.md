# 🏥 Disease Prediction System - AI/ML Web Application

A machine learning-powered web application that predicts possible diseases based on medical symptoms. Built with Flask, scikit-learn, and modern web technologies.

**Status:** ✅ Production Ready | **Version:** 1.0.0

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Running the Application](#running-the-application)
- [How It Works](#how-it-works)
- [API Documentation](#api-documentation)
- [Demo Guide](#demo-guide)
- [Troubleshooting](#troubleshooting)
- [Disclaimer](#disclaimer)

---

## 🎯 Overview

**Disease Prediction System** is an AI-powered medical symptom analyzer that:

- Accepts user-selected medical symptoms
- Uses a trained Random Forest ML model to predict possible diseases
- Displays confidence scores and top 3 disease predictions
- Provides health recommendations for each predicted disease
- Maintains a history of all predictions
- Features a beautiful, responsive web interface

**Perfect for:** Educational purposes, college projects, understanding ML applications in healthcare

---

## ✨ Features

### Core Features
✅ **Symptom Selection Interface** - Easy-to-use checkbox interface for 16+ medical symptoms  
✅ **AI Disease Prediction** - Random Forest classifier trained on medical data  
✅ **Confidence Scoring** - Shows confidence percentage for each prediction  
✅ **Top 3 Predictions** - Displays the 3 most likely diseases  
✅ **Health Recommendations** - Personalized recommendations for each disease  
✅ **Prediction History** - Stores and displays previous predictions  
✅ **Beautiful UI/Dashboard** - Modern, responsive, professional design  
✅ **REST API** - Complete API for integration with other systems  

### Technical Features
✅ **Machine Learning** - scikit-learn Random Forest classifier  
✅ **Backend API** - Flask REST API with 5+ endpoints  
✅ **Database** - SQLite for prediction history  
✅ **Frontend** - HTML5, CSS3, Vanilla JavaScript  
✅ **Responsive Design** - Works on desktop, tablet, and mobile  
✅ **Error Handling** - Comprehensive error messages and validation  

---

## 🛠️ Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Backend** | Flask | 2.3.3 |
| **ML Framework** | scikit-learn | 1.3.1 |
| **Data Processing** | pandas, numpy | 2.0.3, 1.24.3 |
| **Database** | SQLite | Built-in |
| **Frontend** | HTML5, CSS3, JavaScript | ES6+ |
| **Python** | Python | 3.8+ |

---

## 📁 Project Structure

```
disease-prediction-system/
│
├── app.py                          # Flask application & API endpoints
├── model.py                        # ML model training & prediction
├── requirements.txt                # Python dependencies
│
├── data/
│   └── symptoms_data.csv          # Training dataset (50+ samples)
│
├── templates/
│   └── index.html                 # Main web interface
│
├── static/
│   ├── css/
│   │   └── style.css              # Styling (1000+ lines)
│   └── js/
│       └── script.js              # Frontend logic
│
├── docs/
│   └── PROJECT_BOOK.md            # Professional documentation
│
└── README.md                       # This file
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional)

### Step 1: Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd disease-prediction-system

# Or simply navigate to the project directory
cd disease-prediction-system
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- scikit-learn (machine learning)
- pandas (data processing)
- numpy (numerical computing)

### Step 4: Train the ML Model

```bash
python model.py
```

This will:
- Load the training data from `data/symptoms_data.csv`
- Train a Random Forest classifier
- Save the model to `disease_model.pkl`
- Display training progress

**Output:**
```
Loading training data...
Training model on 50 samples with 16 symptoms...
Model trained successfully!
Model saved to disease_model.pkl
```

---

## 🏃 Running the Application

### Start the Flask Server

```bash
python app.py
```

**Expected Output:**
```
🚀 Starting Disease Prediction System...
📊 Model loaded with 16 symptoms
🌐 Server running on http://localhost:5000
Press Ctrl+C to stop the server
```

### Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

The application should load with:
- Header with title and logo
- Left panel with symptom checkboxes
- Right panel showing results placeholder
- Professional blue and white color scheme

---

## 🧠 How It Works

### 1. **Data Collection**
- User selects symptoms from the interface
- Selected symptoms are sent to the backend API

### 2. **ML Prediction**
- Flask receives the symptoms
- Random Forest model predicts possible diseases
- Model returns confidence scores for each disease

### 3. **Results Display**
- Top 3 predictions are displayed with confidence percentages
- Health recommendations are shown
- Prediction is saved to database

### 4. **User Experience**
- Beautiful UI shows results in real-time
- Confidence bars visualize prediction strength
- Medical disclaimer ensures responsible use

### Machine Learning Model Details

**Algorithm:** Random Forest Classifier
- **Estimators:** 100 decision trees
- **Max Depth:** 10 levels
- **Features:** 16 medical symptoms
- **Classes:** 7 diseases
- **Training Samples:** 50+ medical records

**Diseases Predicted:**
1. Common Cold
2. COVID-19
3. Influenza (Flu)
4. Pneumonia
5. Dengue Fever
6. Gastroenteritis
7. Strep Throat

---

## 📡 API Documentation

### Base URL
```
http://localhost:5000/api
```

### Endpoints

#### 1. Get Available Symptoms
```
GET /api/symptoms
```

**Response:**
```json
{
  "success": true,
  "symptoms": ["fever", "cough", "sore_throat", ...],
  "count": 16
}
```

#### 2. Predict Disease
```
POST /api/predict
Content-Type: application/json

{
  "symptoms": {
    "fever": 1,
    "cough": 1,
    "sore_throat": 1,
    ...
  }
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "primary_disease": "Common Cold",
    "confidence": 87.5,
    "top_3_predictions": [
      {"disease": "Common Cold", "confidence": 87.5},
      {"disease": "COVID-19", "confidence": 9.2},
      {"disease": "Influenza", "confidence": 3.3}
    ],
    "recommendations": ["Rest", "Stay hydrated", ...],
    "symptoms_provided": 5,
    "total_symptoms": 16
  }
}
```

#### 3. Get Prediction History
```
GET /api/history
```

**Response:**
```json
{
  "success": true,
  "history": [
    {
      "id": 1,
      "timestamp": "2024-01-15T10:30:00",
      "symptoms": {...},
      "disease": "Common Cold",
      "confidence": 87.5
    }
  ]
}
```

#### 4. Health Check
```
GET /api/health
```

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "symptoms_count": 16
}
```

---

## 🎓 Demo Guide for Examiners

### What to Show

#### 1. **Application Interface** (2 minutes)
- Open http://localhost:5000
- Show the clean, professional UI
- Explain the three main sections:
  - Left: Symptom selection
  - Right: Results display
  - Top: Header with branding

#### 2. **Live Prediction Demo** (3 minutes)

**Demo Scenario 1: Common Cold**
1. Select symptoms: Fever ✓, Cough ✓, Sore Throat ✓, Fatigue ✓, Headache ✓
2. Click "Predict Disease"
3. Show results:
   - Primary prediction: Common Cold (87.5% confidence)
   - Top 3 predictions with confidence scores
   - Health recommendations displayed

**Demo Scenario 2: COVID-19**
1. Clear all (click "Clear All")
2. Select symptoms: Fever ✓, Cough ✓, Loss of Taste ✓, Loss of Smell ✓
3. Click "Predict Disease"
4. Show COVID-19 prediction with recommendations

#### 3. **Technical Explanation** (3 minutes)

**Architecture:**
- **Backend:** Flask REST API with 5 endpoints
- **ML Model:** Random Forest classifier (100 trees)
- **Database:** SQLite for prediction history
- **Frontend:** HTML/CSS/JavaScript with responsive design

**Key Features:**
- 16 medical symptoms for prediction
- 7 different diseases in the model
- Confidence scoring and top-3 predictions
- Health recommendations for each disease
- Prediction history tracking

#### 4. **Code Walkthrough** (2 minutes)

Show examiners:
1. **model.py** - ML model training and prediction logic
2. **app.py** - Flask API endpoints
3. **index.html** - Frontend UI structure
4. **style.css** - Responsive design implementation
5. **script.js** - Frontend logic and API integration

#### 5. **Database & History** (1 minute)
- Explain SQLite database for storing predictions
- Show how prediction history is maintained
- Demonstrate the /api/history endpoint

### Key Points to Emphasize

✅ **Complete ML Pipeline** - Data → Model → Prediction  
✅ **Production-Ready Code** - Error handling, validation, logging  
✅ **Professional UI** - Responsive design, good UX  
✅ **REST API** - Proper API design with JSON responses  
✅ **Database Integration** - SQLite for data persistence  
✅ **Documentation** - Well-commented code and README  

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: "Port 5000 already in use"

**Solution:**
```bash
# On Windows
netstat -ano | findstr :5000

# On macOS/Linux
lsof -i :5000

# Kill the process and restart
python app.py
```

Or use a different port:
```bash
# Modify app.py line: app.run(port=5001)
```

### Issue: "disease_model.pkl not found"

**Solution:**
```bash
python model.py
```

This will train and save the model.

### Issue: "No symptoms loading in the UI"

**Solution:**
1. Check if Flask server is running
2. Open browser console (F12) and check for errors
3. Verify the API endpoint: http://localhost:5000/api/symptoms
4. Check if model.py was executed successfully

### Issue: "Prediction returns 0% confidence"

**Solution:**
1. Ensure at least one symptom is selected
2. Check that symptoms match the training data
3. Verify the model is properly trained
4. Check app.py logs for errors

---

## 📚 Project Documentation

For detailed project documentation, see:
- **PROJECT_BOOK.md** - Complete project documentation with diagrams
- **API_REFERENCE.md** - Detailed API documentation
- **ARCHITECTURE.md** - System architecture and design decisions

---

## ⚠️ Disclaimer

**IMPORTANT:** This application is for **educational and research purposes only**.

- **NOT a medical diagnostic tool** - Do not use for actual medical diagnosis
- **Consult healthcare professionals** - Always see a doctor for medical concerns
- **Limited training data** - Model trained on 50 samples, not representative of all cases
- **Simplified model** - Real medical diagnosis requires extensive clinical evaluation
- **Educational value** - Demonstrates ML concepts and web development

**Always consult with qualified healthcare professionals for accurate diagnosis and treatment.**

---

## 📝 License

This project is created for educational purposes. Feel free to use, modify, and distribute.

---

## 👨‍💻 Author

**Created for:** College Project Presentation  
**Date:** January 2024  
**Purpose:** Demonstrate AI/ML and Web Development skills

---

## 🎯 Learning Outcomes

By studying this project, you will learn:

1. **Machine Learning**
   - Training ML models with scikit-learn
   - Feature engineering and data preprocessing
   - Model evaluation and prediction

2. **Web Development**
   - Building REST APIs with Flask
   - Frontend-backend integration
   - Responsive web design

3. **Full-Stack Development**
   - Database integration (SQLite)
   - Error handling and validation
   - Production-ready code practices

4. **Software Engineering**
   - Project structure and organization
   - Code documentation and comments
   - API design best practices

---

## 🚀 Future Enhancements

Possible improvements for future versions:

- [ ] User authentication and accounts
- [ ] More diseases and symptoms
- [ ] Improved ML model with more training data
- [ ] Mobile app version
- [ ] Integration with real medical databases
- [ ] Doctor consultation booking
- [ ] Multi-language support
- [ ] Advanced analytics dashboard

---

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the code comments
3. Check Flask and scikit-learn documentation
4. Consult the PROJECT_BOOK.md for detailed information

---

**Happy coding! 🎉**

**Good luck with your college presentation! 🍀**
