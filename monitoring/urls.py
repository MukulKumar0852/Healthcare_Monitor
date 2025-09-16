from django.urls import path
from .views import (
    HealthMetricListCreate,
    HealthMetricDetail,
    health_metric_create_view,
    health_metric_list_view,
)

urlpatterns = [
    path('metrics/', HealthMetricListCreate.as_view(), name='health-metrics'),
    path('metrics/<int:pk>/', HealthMetricDetail.as_view(), name='health-metric-detail'),
    path('health_metric_form/', health_metric_create_view, name='health_metric_form'),
    path('health_metric_list/', health_metric_list_view, name='health_metric_list'),
]
