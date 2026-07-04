/**
 * Disease Prediction System - Frontend JavaScript
 * Handles UI interactions and API communication
 */

const API_BASE = 'https://5000-ihr8mp3a6h0rtttnsyu0k-7634daff.sg1.manus.computer/api';
let allSymptoms = [];
let selectedSymptoms = {};

// DOM Elements
const symptomsContainer = document.getElementById('symptomsContainer');
const predictBtn = document.getElementById('predictBtn');
const clearBtn = document.getElementById('clearBtn');
const resultsPlaceholder = document.getElementById('resultsPlaceholder');
const resultsContent = document.getElementById('resultsContent');
const errorMessage = document.getElementById('errorMessage');

/**
 * Initialize the application
 */
async function init() {
    console.log('Initializing Disease Prediction System...');
    await loadSymptoms();
    attachEventListeners();
}

/**
 * Load symptoms from API
 */
async function loadSymptoms() {
    try {
        const response = await fetch(`${API_BASE}/symptoms`);
        const data = await response.json();
        
        if (data.success) {
            allSymptoms = data.symptoms;
            renderSymptoms();
            console.log(`Loaded ${allSymptoms.length} symptoms`);
        } else {
            showError('Failed to load symptoms');
        }
    } catch (error) {
        console.error('Error loading symptoms:', error);
        showError('Error loading symptoms: ' + error.message);
    }
}

/**
 * Render symptoms as checkboxes
 */
function renderSymptoms() {
    symptomsContainer.innerHTML = '';
    
    allSymptoms.forEach(symptom => {
        const item = document.createElement('div');
        item.className = 'symptom-item';
        
        const checkbox = document.createElement('input');
        checkbox.type = 'checkbox';
        checkbox.id = `symptom_${symptom}`;
        checkbox.value = symptom;
        checkbox.addEventListener('change', handleSymptomChange);
        
        const label = document.createElement('label');
        label.htmlFor = `symptom_${symptom}`;
        label.textContent = formatSymptomName(symptom);
        
        item.appendChild(checkbox);
        item.appendChild(label);
        symptomsContainer.appendChild(item);
    });
}

/**
 * Format symptom name for display
 */
function formatSymptomName(symptom) {
    return symptom
        .split('_')
        .map(word => word.charAt(0).toUpperCase() + word.slice(1))
        .join(' ');
}

/**
 * Handle symptom checkbox change
 */
function handleSymptomChange(event) {
    const symptom = event.target.value;
    selectedSymptoms[symptom] = event.target.checked ? 1 : 0;
    console.log('Selected symptoms:', selectedSymptoms);
}

/**
 * Attach event listeners
 */
function attachEventListeners() {
    predictBtn.addEventListener('click', handlePredict);
    clearBtn.addEventListener('click', handleClear);
}

/**
 * Handle predict button click
 */
async function handlePredict() {
    const selectedCount = Object.values(selectedSymptoms).reduce((a, b) => a + b, 0);
    
    if (selectedCount === 0) {
        showError('Please select at least one symptom');
        return;
    }
    
    predictBtn.disabled = true;
    predictBtn.innerHTML = '<span class="spinner-small"></span> Analyzing...';
    errorMessage.style.display = 'none';
    
    try {
        const startTime = Date.now();
        
        const response = await fetch(`${API_BASE}/predict`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ symptoms: selectedSymptoms })
        });
        
        const data = await response.json();
        const analysisTime = ((Date.now() - startTime) / 1000).toFixed(2);
        
        if (data.success) {
            displayResults(data.data, analysisTime);
        } else {
            showError('Prediction failed: ' + data.error);
        }
    } catch (error) {
        console.error('Error during prediction:', error);
        showError('Error during prediction: ' + error.message);
    } finally {
        predictBtn.disabled = false;
        predictBtn.innerHTML = '<span class="btn-icon">🔍</span> Predict Disease';
    }
}

/**
 * Display prediction results
 */
function displayResults(result, analysisTime) {
    // Hide placeholder, show results
    resultsPlaceholder.style.display = 'none';
    resultsContent.style.display = 'flex';
    
    // Update primary prediction
    const confidence = result.confidence.toFixed(1);
    document.getElementById('diseaseName').textContent = result.primary_disease;
    document.getElementById('confidenceBadge').textContent = confidence + '%';
    document.getElementById('confidenceText').textContent = `Confidence: ${confidence}%`;
    
    // Animate confidence bar
    const confidenceFill = document.getElementById('confidenceFill');
    confidenceFill.style.width = '0%';
    setTimeout(() => {
        confidenceFill.style.width = confidence + '%';
    }, 100);
    
    // Display top 3 predictions
    const predictionsList = document.getElementById('predictionsList');
    predictionsList.innerHTML = '';
    result.top_3_predictions.forEach((pred, index) => {
        const item = document.createElement('div');
        item.className = 'prediction-item';
        item.innerHTML = `
            <span class="prediction-disease">${index + 1}. ${pred.disease}</span>
            <span class="prediction-confidence">${pred.confidence.toFixed(1)}%</span>
        `;
        predictionsList.appendChild(item);
    });
    
    // Display recommendations
    const recommendationsList = document.getElementById('recommendationsList');
    recommendationsList.innerHTML = '';
    result.recommendations.forEach(rec => {
        const item = document.createElement('li');
        item.textContent = rec;
        recommendationsList.appendChild(item);
    });
    
    // Update analysis info
    document.getElementById('symptomsAnalyzed').textContent = result.symptoms_provided;
    document.getElementById('analysisTime').textContent = analysisTime + 's';
    
    console.log('Results displayed successfully');
}

/**
 * Handle clear button click
 */
function handleClear() {
    // Clear all checkboxes
    document.querySelectorAll('input[type="checkbox"]').forEach(checkbox => {
        checkbox.checked = false;
    });
    
    // Clear selected symptoms
    selectedSymptoms = {};
    
    // Hide results
    resultsContent.style.display = 'none';
    resultsPlaceholder.style.display = 'flex';
    errorMessage.style.display = 'none';
    
    console.log('Cleared all selections');
}

/**
 * Show error message
 */
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
    resultsContent.style.display = 'none';
    resultsPlaceholder.style.display = 'flex';
    console.error('Error:', message);
}

/**
 * Initialize on page load
 */
document.addEventListener('DOMContentLoaded', init);

/**
 * Handle keyboard shortcuts
 */
document.addEventListener('keydown', (event) => {
    // Ctrl/Cmd + Enter to predict
    if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') {
        handlePredict();
    }
    
    // Ctrl/Cmd + Shift + C to clear
    if ((event.ctrlKey || event.metaKey) && event.shiftKey && event.key === 'C') {
        handleClear();
    }
});

console.log('Disease Prediction System loaded successfully');
