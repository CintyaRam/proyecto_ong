from django.urls import path
from .views import *

urlpatterns = [
    path('voluntarios/', lista_voluntarios, name="voluntario_list"),
    path('voluntarios/crear/', VoluntarioCreateView.as_view(), name="voluntario_create"),
    path('voluntarios/editar/<int:pk>/', VoluntarioUpdateView.as_view(), name="voluntario_edit"),
    path('voluntarios/eliminar/<int:pk>/', VoluntarioDeleteView.as_view(), name="voluntario_delete"),
    path('eventos/', lista_eventos, name="evento_list"),
    path('eventos/crear/', EventoCreateView.as_view(), name="evento_create"),
    path('eventos/editar/<int:pk>/', EventoUpdateView.as_view(), name="evento_edit"),
    path('eventos/eliminar/<int:pk>/', EventoDeleteView.as_view(), name="evento_delete"),
    path('voluntarios/<int:id>/', detalle_voluntario, name="voluntario_detalle"),
    path('eventos/<int:id>/', detalle_evento, name="evento_detalle"),
]