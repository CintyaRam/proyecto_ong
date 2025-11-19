from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView, TemplateView
from .models import Voluntario, Evento
from .forms import VoluntarioForm, EventoForm
from django.shortcuts import render, get_object_or_404

# HOME
class HomeView(TemplateView):
    template_name = "home.html"
# LISTA
def lista_voluntarios(request):
    voluntarios = Voluntario.objects.all()
    return render(request, "listar_voluntarios.html", {
        "voluntarios": voluntarios
    })

# CREAR
class VoluntarioCreateView(CreateView):
    model = Voluntario
    form_class = VoluntarioForm
    template_name = "form_voluntario.html"
    success_url = reverse_lazy("voluntario_list")


# EDITAR
class VoluntarioUpdateView(UpdateView):
    model = Voluntario
    form_class = VoluntarioForm
    template_name = "form_voluntario.html"
    success_url = reverse_lazy("voluntario_list")


# ELIMINAR
class VoluntarioDeleteView(DeleteView):
    model = Voluntario
    template_name = "eliminar_voluntario.html"
    success_url = reverse_lazy("voluntario_list")

def lista_eventos(request):
    eventos = Evento.objects.all()
    return render(request, "listar_eventos.html", {
        "eventos": eventos
    })


class EventoCreateView(CreateView):
    model = Evento
    form_class = EventoForm
    template_name = "form_evento.html"
    success_url = reverse_lazy("evento_list")


class EventoUpdateView(UpdateView):
    model = Evento
    form_class = EventoForm
    template_name = "form_evento.html"
    success_url = reverse_lazy("evento_list")


class EventoDeleteView(DeleteView):
    model = Evento
    template_name = "eliminar_evento.html"
    success_url = reverse_lazy("evento_list")

def detalle_voluntario(request, id):
    voluntario = Voluntario.objects.get(id=id)
    return render(request, "detalle_voluntario.html", {
        "voluntario": voluntario
    })

def detalle_evento(request, id):
    evento = Evento.objects.get(id=id)
    return render(request, "detalle_evento.html", {
        "evento": evento
    })