from django.urls import path
from . import views

urlpatterns = [
    # Estudiantes
    path('estudiantes/', views.EstudianteListView.as_view(), name='estudiante_list'),
    path('estudiantes/nuevo/', views.EstudianteCreateView.as_view(), name='estudiante_create'),
    path('estudiantes/<int:pk>/editar/', views.EstudianteUpdateView.as_view(), name='estudiante_update'),
    path('estudiantes/<int:pk>/eliminar/', views.EstudianteDeleteView.as_view(), name='estudiante_delete'),
    path('estudiantes/<int:pk>/', views.EstudianteDetailView.as_view(), name='estudiante_detail'),

    # Evaluaciones
    path('evaluaciones/', views.EvaluacionListView.as_view(), name='evaluacion_list'),
    path('evaluaciones/nuevo/', views.EvaluacionCreateView.as_view(), name='evaluacion_create'),
    path('evaluaciones/<int:pk>/editar/', views.EvaluacionUpdateView.as_view(), name='evaluacion_update'),
    path('evaluaciones/<int:pk>/eliminar/', views.EvaluacionDeleteView.as_view(), name='evaluacion_delete'),
]
