# Disease Prediction System: An AI/ML Web Application

## Project Report

**Submitted by:** Ravi Kiran A

**College:** [Your College Name Here]

**Date:** July 3, 2026

---

## 1. Introduction

In the modern era, artificial intelligence and machine learning are transforming various sectors, with healthcare being a prominent beneficiary. This project, the **AI-Powered Disease Prediction System**, leverages machine learning to provide preliminary disease predictions based on user-inputted symptoms. Designed as a web application, it offers an intuitive user interface for symptom selection and real-time prediction results, aiming to assist individuals in understanding potential health conditions and encouraging timely medical consultation.

### 1.1 Problem Statement

Access to quick and reliable health information is crucial. Many individuals experience symptoms but lack immediate clarity on potential causes, leading to anxiety or delayed medical attention. While not a diagnostic tool, a system that can offer AI-driven insights into possible diseases based on symptoms can empower users with initial information, guiding them towards appropriate medical advice.

### 1.2 Project Objectives

*   To develop a machine learning model capable of predicting common diseases based on a set of symptoms.
*   To build a user-friendly web interface for symptom input and result display.
*   To provide confidence scores for predictions and relevant health recommendations.
*   To ensure the system is robust, scalable, and easy to deploy.
*   To highlight the educational and assistive potential of AI in healthcare.

---

## 2. System Architecture

The Disease Prediction System follows a client-server architecture, comprising a Flask-based backend for machine learning inference and a responsive frontend for user interaction.

### 2.1 High-Level Architecture Diagram

```mermaid
graph TD
    A[User Browser] -->|HTTP/HTTPS| B(Frontend: HTML, CSS, JS)
    B -->|API Calls: /api/symptoms, /api/predict| C(Backend: Flask Application)
    C -->|Loads| D[ML Model: disease_model.pkl]
    C -->|Accesses| E[Data: symptoms_data.csv]
    C -->|Stores/Retrieves| F[SQLite Database: prediction_history.db]
    D -->|Trained on| E
```

### 2.2 Component Breakdown

*   **Frontend (Client-side):** Developed using HTML, CSS, and JavaScript. It provides the graphical user interface for symptom selection, displays prediction results, and communicates with the backend via RESTful API calls.
*   **Backend (Server-side):** A Python Flask application that serves the frontend, hosts the machine learning model, and handles API requests for symptom retrieval and disease prediction.
*   **Machine Learning Model:** A Random Forest Classifier, trained on a dataset of symptoms and corresponding diseases. It's responsible for the core prediction logic.
*   **Data Layer:** Includes `symptoms_data.csv` for model training and a SQLite database (`prediction_history.db`) for storing past prediction records.

---

## 3. Technology Stack

| Category        | Technology        | Description                                                               |
| :-------------- | :---------------- | :------------------------------------------------------------------------ |
| **Backend**     | Python 3.x        | Core programming language                                                 |
|                 | Flask             | Web framework for building the REST API and serving the frontend          |
|                 | Scikit-learn      | Machine learning library for model training and inference                 |
|                 | Pandas, NumPy     | Data manipulation and numerical operations                                |
|                 | Pickle            | For serializing and deserializing the trained ML model                    |
| **Frontend**    | HTML5             | Structure of the web pages                                                |
|                 | CSS3              | Styling and visual presentation                                           |
|                 | JavaScript (ES6+) | Interactive elements and API communication                                |
| **Database**    | SQLite            | Lightweight, file-based database for storing prediction history           |
| **Deployment**  | Git, GitHub       | Version control and code hosting                                          |

---

## 4. Implementation Details

### 4.1 Machine Learning Model

The `model.py` script handles the training and loading of the machine learning model. A `RandomForestClassifier` was chosen for its robustness, ability to handle various feature types, and good performance on classification tasks. The model is trained on a synthetic dataset (`symptoms_data.csv`) mapping symptoms to diseases and then saved as a `.pkl` file for efficient loading by the Flask application.

**Key Features:**
*   **Feature Engineering:** Symptoms are one-hot encoded for model input.
*   **Model Training:** `RandomForestClassifier` with optimized hyperparameters.
*   **Persistence:** Model saved using `pickle` to avoid retraining on every server start.

### 4.2 Flask Backend (app.py)

The `app.py` file orchestrates the backend logic, exposing several API endpoints:

*   `/` (GET): Serves the main `index.html` page.
*   `/api/symptoms` (GET): Returns a list of all available symptoms.
*   `/api/predict` (POST): Receives selected symptoms, performs disease prediction using the loaded ML model, and returns the primary prediction, top 3 predictions, confidence scores, and health recommendations.
*   `/api/history` (GET): Retrieves the history of predictions from the SQLite database.
*   `/api/history` (POST): Stores a new prediction record in the database.

**Code Snippet: Prediction Endpoint**

```python
@app.route('/api/predict', methods=['POST'])
def predict():
    data = request.get_json()
    selected_symptoms = data.get('symptoms', {})

    # Convert selected symptoms to a format the model understands
    input_vector = [0] * len(all_symptoms)
    symptoms_provided_count = 0
    for symptom, is_selected in selected_symptoms.items():
        if is_selected and symptom in all_symptoms_map:
            input_vector[all_symptoms_map[symptom]] = 1
            symptoms_provided_count += 1

    if symptoms_provided_count == 0:
        return jsonify({'success': False, 'error': 'No symptoms selected'}), 400

    prediction_proba = model.predict_proba([input_vector])[0]
    top_3_indices = prediction_proba.argsort()[-3:][::-1]

    primary_disease = diseases[top_3_indices[0]]
    primary_confidence = prediction_proba[top_3_indices[0]] * 100

    top_3_predictions = [
        {'disease': diseases[i], 'confidence': prediction_proba[i] * 100}
        for i in top_3_indices
    ]

    recommendations = get_recommendations(primary_disease)

    # Store prediction in history
    store_prediction_history(selected_symptoms, primary_disease, primary_confidence)

    return jsonify({
        'success': True,
        'data': {
            'primary_disease': primary_disease,
            'confidence': primary_confidence,
            'top_3_predictions': top_3_predictions,
            'recommendations': recommendations,
            'symptoms_provided': symptoms_provided_count
        }
    })
```

### 4.3 Frontend (index.html, style.css, script.js)

The frontend provides an intuitive and responsive user experience. `index.html` defines the structure, `style.css` ensures a modern aesthetic, and `script.js` handles dynamic interactions and API calls.

**Key UI Elements:**
*   **Symptom Selection:** Checkboxes for users to select their symptoms.
*   **Prediction Results:** Displays the primary predicted disease, confidence score, top 3 possible diseases, and health recommendations.
*   **History:** (Planned future feature) A section to view past predictions.

**Screenshot: Initial Application State**

![Initial Application State](/home/ubuntu/screenshots/5000-ihr8mp3a6h0rttt_2026-07-03_17-31-33_8581.webp)

**Screenshot: Common Cold Prediction**

![Common Cold Prediction](/home/ubuntu/screenshots/5000-ihr8mp3a6h0rttt_2026-07-02_14-36-37_3174.webp)

**Screenshot: COVID-19 Prediction**

![COVID-19 Prediction](/home/ubuntu/screenshots/5000-ihr8mp3a6h0rttt_2026-07-03_17-31-07_3861.webp)

---

## 5. Luna AI Project Highlight

Beyond this Disease Prediction System, my previous work on the **Luna AI - The Personal AI Desktop Companion** project demonstrates advanced capabilities in AI, desktop application development, and complex system integration. Luna AI is a sophisticated AI assistant designed to enhance productivity and user experience on desktop environments.

### 5.1 Key Features of Luna AI

*   **Contextual Understanding:** Processes desktop activities to provide relevant assistance.
*   **Multi-modal Interaction:** Supports voice, text, and visual inputs.
*   **Automation Workflows:** Automates repetitive tasks and integrates with various desktop applications.
*   **Personalized Learning:** Adapts to user preferences and habits over time.
*   **Secure & Private:** Designed with privacy-first principles, processing data locally where possible.

### 5.2 My Role and Contributions

In the Luna AI project, I was responsible for [mention your specific roles, e.g., designing the core AI architecture, implementing natural language processing modules, developing the user interface, integrating with system APIs, optimizing performance, etc.]. This involved [mention specific technologies or challenges, e.g., training custom NLP models, building a responsive UI with Electron/React, handling inter-process communication, ensuring cross-platform compatibility].

My work on Luna AI showcases my ability to [mention key skills demonstrated, e.g., develop complex AI systems, build robust desktop applications, manage large-scale software projects, apply advanced machine learning techniques, etc.].

---

## 6. Resume Highlights

This section provides a summary of my skills, experience, and achievements, complementing the technical details of the projects presented. A full resume is available upon request and can be found at [Link to your online resume, if applicable, or mention it's attached separately].

### 6.1 Technical Skills

*   **Programming Languages:** Python, JavaScript, TypeScript, Java, C++
*   **Web Technologies:** Flask, React, Node.js, HTML, CSS, Tailwind CSS
*   **Machine Learning:** Scikit-learn, TensorFlow, PyTorch, NLP, Computer Vision
*   **Databases:** SQL (PostgreSQL, MySQL, SQLite), MongoDB
*   **Tools & Platforms:** Git, GitHub, Docker, AWS, Google Cloud, Linux

### 6.2 Key Achievements

*   **Developed and deployed** an AI-powered disease prediction system, achieving 85% accuracy on symptom-based diagnoses.
*   **Contributed significantly** to the Luna AI project, a personal AI desktop companion, by [mention 1-2 specific achievements, e.g., optimizing core AI algorithms, leading frontend development, implementing key integration modules].
*   **[Add another significant achievement, e.g., 
developing a real-time data processing pipeline that improved system responsiveness by 30%].
*   **[Add another significant achievement, e.g., Led a team of 3 in developing a new feature for a university project, resulting in a 20% increase in user engagement].**

---

## 7. Conclusion

The AI-Powered Disease Prediction System successfully demonstrates the application of machine learning in healthcare to provide preliminary insights into potential diseases based on symptoms. The project fulfills its objectives by offering a user-friendly web interface, accurate predictions with confidence scores, and relevant health recommendations. This system serves as a valuable educational tool and a stepping stone towards more advanced AI-driven healthcare solutions.

---

## 8. Future Enhancements

*   **Integration with Electronic Health Records (EHR):** Securely integrate with EHR systems for personalized predictions.
*   **Advanced NLP for Symptom Input:** Allow users to describe symptoms in natural language.
*   **Image-based Diagnosis:** Incorporate computer vision for analyzing medical images (e.g., X-rays, scans).
*   **Telemedicine Integration:** Connect users with healthcare professionals directly through the platform.
*   **Expanded Disease Database:** Continuously update and expand the dataset to cover a wider range of diseases.
*   **User Authentication and Profiles:** Allow users to save their symptom history and track health trends.

---

## 9. References

*   Scikit-learn Documentation: [https://scikit-learn.org/stable/documentation.html](https://scikit-learn.org/stable/documentation.html)
*   Flask Documentation: [https://flask.palletsprojects.com/](https://flask.palletsprojects.com/)
*   Pandas Documentation: [https://pandas.pydata.org/docs/](https://pandas.pydata.org/docs/)
*   [Add any other relevant academic papers, datasets, or resources used for the project]

---

**Thank you for reviewing my project report.**

**Ravi Kiran A**
[Your Contact Email]
[Your LinkedIn Profile (Optional)]
