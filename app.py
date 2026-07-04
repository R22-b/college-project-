"""
Flask Backend for Disease Prediction System
Provides REST API endpoints for disease prediction
"""

from flask import Flask, render_template, request, jsonify
from model import DiseasePredictor
import json
from datetime import datetime
import sqlite3
import os

app = Flask(__name__)

# Initialize ML model
predictor = DiseasePredictor()
predictor.load_model()

# Database setup
DB_FILE = 'predictions.db'

def init_db():
    """Initialize SQLite database"""
    if not os.path.exists(DB_FILE):
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute('''CREATE TABLE predictions
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      timestamp TEXT,
                      symptoms TEXT,
                      predicted_disease TEXT,
                      confidence REAL)''')
        conn.commit()
        conn.close()

def save_prediction(symptoms, disease, confidence):
    """Save prediction to database"""
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute('INSERT INTO predictions (timestamp, symptoms, predicted_disease, confidence) VALUES (?, ?, ?, ?)',
                  (datetime.now().isoformat(), json.dumps(symptoms), disease, confidence))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error saving prediction: {e}")

def get_prediction_history():
    """Get prediction history from database"""
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute('SELECT * FROM predictions ORDER BY timestamp DESC LIMIT 10')
        rows = c.fetchall()
        conn.close()
        
        history = []
        for row in rows:
            history.append({
                'id': row[0],
                'timestamp': row[1],
                'symptoms': json.loads(row[2]),
                'disease': row[3],
                'confidence': row[4]
            })
        return history
    except Exception as e:
        print(f"Error retrieving history: {e}")
        return []

# Initialize database
init_db()

@app.route('/')
def home():
    """Render main page"""
    return render_template('index.html')

@app.route('/api/symptoms', methods=['GET'])
def get_symptoms():
    """Get list of available symptoms"""
    try:
        symptoms = predictor.get_symptoms()
        return jsonify({
            'success': True,
            'symptoms': symptoms,
            'count': len(symptoms)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/predict', methods=['POST'])
def predict():
    """Predict disease based on symptoms"""
    try:
        data = request.json
        symptoms = data.get('symptoms', {})
        
        if not symptoms:
            return jsonify({
                'success': False,
                'error': 'No symptoms provided'
            }), 400
        
        # Get prediction
        result = predictor.predict(symptoms)
        
        # Get recommendations
        disease = result['primary_disease']
        recommendations = predictor.get_recommendations(disease)
        
        # Add recommendations to result
        result['recommendations'] = recommendations
        
        # Save to database
        save_prediction(symptoms, disease, result['confidence'])
        
        return jsonify({
            'success': True,
            'data': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/history', methods=['GET'])
def history():
    """Get prediction history"""
    try:
        history_data = get_prediction_history()
        return jsonify({
            'success': True,
            'history': history_data
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': predictor.model is not None,
        'symptoms_count': len(predictor.get_symptoms())
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500

if __name__ == '__main__':
    print("🚀 Starting Disease Prediction System...")
    print("📊 Model loaded with {} symptoms".format(len(predictor.get_symptoms())))
    print("🌐 Server running on http://localhost:5000")
    print("Press Ctrl+C to stop the server\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
