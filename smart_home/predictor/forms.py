from django import forms

class EnergyPredictionForm(forms.Form):
    # Environmental Sensors
    T1 = forms.FloatField(
        label='Kitchen Temp (°C)', 
        initial=21.0,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    RH_1 = forms.FloatField(
        label='Kitchen Humidity (%)', 
        initial=40.0,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    T3 = forms.FloatField(
        label='Laundry Temp (°C)', 
        initial=22.0,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    RH_3 = forms.FloatField(
        label='Laundry Humidity (%)', 
        initial=38.0,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    T8 = forms.FloatField(
        label='Bedroom Temp (°C)', 
        initial=20.5,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    RH_8 = forms.FloatField(
        label='Bedroom Humidity (%)', 
        initial=42.0,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    T_out = forms.FloatField(
        label='Outdoor Temp (°C)', 
        initial=10.0,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    Press_mm_hg = forms.FloatField(
        label='Pressure (mm Hg)', 
        initial=750.0,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    
    # Time features
    hour = forms.IntegerField(
        label='Hour of Day (0-23)', 
        initial=18,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 23})
    )
    day_of_week = forms.IntegerField(
        label='Day of Week (0=Mon, 6=Sun)', 
        initial=4,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 6})
    )