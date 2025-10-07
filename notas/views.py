from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Estudiante, Evaluacion
from .forms import EstudianteForm, EvaluacionForm

# Estudiantes
class EstudianteListView(ListView):
    model = Estudiante
    template_name = 'notas/estudiante_list.html'
    context_object_name = 'estudiantes'

class EstudianteCreateView(CreateView):
    model = Estudiante
    form_class = EstudianteForm
    template_name = 'notas/estudiante_form.html'
    success_url = reverse_lazy('estudiante_list')

class EstudianteUpdateView(UpdateView):
    model = Estudiante
    form_class = EstudianteForm
    template_name = 'notas/estudiante_form.html'
    success_url = reverse_lazy('estudiante_list')

class EstudianteDeleteView(DeleteView):
    model = Estudiante
    template_name = 'notas/estudiante_confirm_delete.html'
    success_url = reverse_lazy('estudiante_list')

class EstudianteDetailView(DetailView):
    model = Estudiante
    template_name = 'notas/estudiante_detail.html'
    context_object_name = 'estudiante'

# Evaluaciones
class EvaluacionListView(ListView):
    model = Evaluacion
    template_name = 'notas/evaluacion_list.html'
    context_object_name = 'evaluaciones'

class EvaluacionCreateView(CreateView):
    model = Evaluacion
    form_class = EvaluacionForm
    template_name = 'notas/evaluacion_form.html'
    success_url = reverse_lazy('evaluacion_list')

class EvaluacionUpdateView(UpdateView):
    model = Evaluacion
    form_class = EvaluacionForm
    template_name = 'notas/evaluacion_form.html'
    success_url = reverse_lazy('evaluacion_list')

class EvaluacionDeleteView(DeleteView):
    model = Evaluacion
    template_name = 'notas/evaluacion_confirm_delete.html'
    success_url = reverse_lazy('evaluacion_list')

