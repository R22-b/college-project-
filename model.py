"""
Machine Learning Model for Disease Prediction
Trains a Random Forest classifier on medical symptoms data
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle
import os

class DiseasePredictor:
    def __init__(self, model_path='disease_model.pkl', data_path='data/symptoms_data.csv'):
        self.model_path = model_path
        self.data_path = data_path
        self.model = None
        self.symptoms = None
        self.label_encoder = LabelEncoder()
        
    def train(self):
        """Train the ML model on symptoms data"""
        print("Loading training data...")
        df = pd.read_csv(self.data_path)
        
        # Separate features and target
        X = df.drop('disease', axis=1)
        y = df['disease']
        
        # Store symptoms for later use
        self.symptoms = list(X.columns)
        
        print(f"Training model on {len(df)} samples with {len(self.symptoms)} symptoms...")
        
        # Train Random Forest model
        self.model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
        self.model.fit(X, y)
        
        # Encode labels
        self.label_encoder.fit(y)
        
        print("Model trained successfully!")
        self.save_model()
        
    def save_model(self):
        """Save trained model to disk"""
        with open(self.model_path, 'wb') as f:
            pickle.dump({
                'model': self.model,
                'symptoms': self.symptoms,
                'label_encoder': self.label_encoder
            }, f)
        print(f"Model saved to {self.model_path}")
        
    def load_model(self):
        """Load trained model from disk"""
        if not os.path.exists(self.model_path):
            print("Model not found. Training new model...")
            self.train()
        else:
            with open(self.model_path, 'rb') as f:
                data = pickle.load(f)
                self.model = data['model']
                self.symptoms = data['symptoms']
                self.label_encoder = data['label_encoder']
            print("Model loaded successfully!")
            
    def predict(self, symptoms_dict):
        """
        Predict disease based on symptoms
        
        Args:
            symptoms_dict: Dictionary with symptom names as keys and 1/0 as values
            
        Returns:
            Dictionary with predictions and confidence scores
        """
        if self.model is None:
            self.load_model()
            
        # Create feature vector
        X = np.zeros(len(self.symptoms))
        for i, symptom in enumerate(self.symptoms):
            if symptom in symptoms_dict:
                X[i] = symptoms_dict[symptom]
                
        X = X.reshape(1, -1)
        
        # Get predictions
        prediction = self.model.predict(X)[0]
        probabilities = self.model.predict_proba(X)[0]
        
        # Get top 3 predictions
        top_indices = np.argsort(probabilities)[-3:][::-1]
        top_diseases = self.model.classes_[top_indices]
        top_scores = probabilities[top_indices]
        
        result = {
            'primary_disease': prediction,
            'confidence': float(probabilities[np.where(self.model.classes_ == prediction)][0]) * 100,
            'top_3_predictions': [
                {
                    'disease': str(disease),
                    'confidence': float(score) * 100
                }
                for disease, score in zip(top_diseases, top_scores)
            ],
            'symptoms_provided': sum(symptoms_dict.values()),
            'total_symptoms': len(self.symptoms)
        }
        
        return result
    
    def get_symptoms(self):
        """Get list of all available symptoms"""
        if self.symptoms is None:
            self.load_model()
        return self.symptoms
    
    def get_recommendations(self, disease):
        """Get health recommendations for a disease"""
        recommendations = {
            'Common Cold': [
                'Rest and get plenty of sleep',
                'Stay hydrated - drink water, warm tea, or soup',
                'Use a humidifier to ease congestion',
                'Gargle with salt water for sore throat',
                'Consider over-the-counter cold medicine',
                'Avoid close contact with others'
            ],
            'COVID-19': [
                'Isolate for at least 5-10 days',
                'Monitor your symptoms closely',
                'Stay hydrated and rest',
                'Use fever-reducing medications as needed',
                'Consult a healthcare provider if symptoms worsen',
                'Get tested to confirm diagnosis'
            ],
            'Influenza': [
                'Rest and avoid strenuous activities',
                'Stay hydrated with fluids',
                'Use antiviral medications if prescribed',
                'Take fever-reducing medications',
                'Avoid contact with others for 5-7 days',
                'Consult a doctor for severe symptoms'
            ],
            'Pneumonia': [
                'Seek immediate medical attention',
                'Get chest X-ray for confirmation',
                'Take prescribed antibiotics as directed',
                'Rest and avoid physical exertion',
                'Stay hydrated and use a humidifier',
                'Monitor oxygen levels if possible'
            ],
            'Dengue Fever': [
                'Seek medical care immediately',
                'Rest and avoid strenuous activities',
                'Stay hydrated with oral rehydration solutions',
                'Use fever-reducing medications',
                'Avoid aspirin and NSAIDs',
                'Monitor for warning signs and seek emergency care if needed'
            ],
            'Gastroenteritis': [
                'Stay hydrated with clear fluids',
                'Eat bland foods like crackers, rice, or toast',
                'Avoid dairy, fatty, and spicy foods',
                'Rest until symptoms improve',
                'Use over-the-counter anti-diarrheal medications if needed',
                'Seek medical care if symptoms persist for more than 3 days'
            ],
            'Strep Throat': [
                'Seek medical care for throat culture or rapid test',
                'Take prescribed antibiotics as directed',
                'Rest and avoid strenuous activities',
                'Gargle with warm salt water',
                'Use throat lozenges or honey for pain relief',
                'Avoid sharing utensils and personal items'
            ]
        }
        
        return recommendations.get(disease, [
            'Consult with a healthcare professional',
            'Rest and stay hydrated',
            'Monitor your symptoms',
            'Seek medical attention if symptoms worsen'
        ])


# Initialize and train model on startup
if __name__ == '__main__':
    predictor = DiseasePredictor()
    predictor.train()
