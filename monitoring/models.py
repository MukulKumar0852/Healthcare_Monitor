from django.db import models

class HealthMetric(models.Model):
    patient_id = models.CharField(max_length=50)
    patient_name = models.CharField(max_length=50, default="Unknown")
    heart_rate = models.IntegerField()
    blood_pressure = models.CharField(max_length=20)
    temperature = models.FloatField()
    oxygen_saturation = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_id} at {self.timestamp}"
