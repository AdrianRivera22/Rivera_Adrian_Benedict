import os
import joblib
import pandas as pd
from django.shortcuts import render
from django.conf import settings
from .forms import EnergyPredictionForm

# Load models once when the app starts
MODEL_PATH = os.path.join(settings.BASE_DIR, 'predictor', 'ml_models', 'energy_rf_model.pkl')
SCALER_PATH = os.path.join(settings.BASE_DIR, 'predictor', 'ml_models', 'energy_scaler.pkl')

rf_model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

def predict_energy(request):
    prediction = None
    alert_class = ""
    
    if request.method == 'POST':
        form = EnergyPredictionForm(request.POST)
        if form.is_valid():
            # 1. Extract data into a DataFrame (must match the training column order exactly)
            input_data = pd.DataFrame([form.cleaned_data])
            
            # 2. Scale the input data
            scaled_data = scaler.transform(input_data)
            
            # 3. Predict (Returns 0 or 1)
            result = rf_model.predict(scaled_data)[0]
            
            # 4. Format the output for Bootstrap
            if result == 1:
                prediction = "High Energy Usage Detected (>60 Wh)"
                alert_class = "alert-danger" # Bootstrap red alert
            else:
                prediction = "Low/Normal Energy Usage (<=60 Wh)"
                alert_class = "alert-success" # Bootstrap green alert
    else:
        form = EnergyPredictionForm()

    context = {
        'form': form,
        'prediction': prediction,
        'alert_class': alert_class
    }
    return render(request, 'predictor/index.html', context)