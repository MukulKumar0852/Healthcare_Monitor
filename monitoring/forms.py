from django import forms

class HealthMetricForm(forms.Form):
    patient_name = forms.CharField(max_length=100, required=False)
    patient_id = forms.CharField(label='Patient ID', max_length=100)
    heart_rate = forms.IntegerField(label='Heart Rate')
    blood_pressure = forms.CharField(label='Blood Pressure', max_length=20)
    temperature = forms.FloatField(label='Temperature')
    oxygen_saturation = forms.FloatField(label='Oxygen Saturation')
    timestamp = forms.CharField(label='Timestamp', max_length=100)
