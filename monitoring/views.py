from rest_framework import generics
from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from .models import HealthMetric
from .serializers import HealthMetricSerializer
from .forms import HealthMetricForm


class HealthMetricListCreate(generics.ListCreateAPIView):
    queryset = HealthMetric.objects.all().order_by('-timestamp')
    serializer_class = HealthMetricSerializer


class HealthMetricDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = HealthMetric.objects.all()
    serializer_class = HealthMetricSerializer


def health_metric_create_view(request):
    if request.method == 'POST':
        form = HealthMetricForm(request.POST)
        if form.is_valid():
            HealthMetric.objects.create(
                patient_id=form.cleaned_data['patient_id'],
                patient_name=form.cleaned_data.get('patient_name', ''),  # Assuming patient_name is in form
                heart_rate=form.cleaned_data['heart_rate'],
                blood_pressure=form.cleaned_data['blood_pressure'],
                temperature=form.cleaned_data['temperature'],
                oxygen_saturation=form.cleaned_data['oxygen_saturation'],
                timestamp=form.cleaned_data['timestamp'],
            )
            return redirect('health_metric_list')
    else:
        form = HealthMetricForm()
    return render(request, 'health_metric_form.html', {'form': form})


def health_metric_list_view(request):
    metrics = HealthMetric.objects.all().order_by('-timestamp')

    # Filter by patient_id if query parameter provided
    patient_id = request.GET.get('patient_id')
    if patient_id:
        metrics = metrics.filter(patient_id__icontains=patient_id)

    # Pagination: 10 metrics per page
    paginator = Paginator(metrics, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'patient_id': patient_id or '',
    }
    return render(request, 'health_metric_list.html', context)
