from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Aluno, Curso, Cidade 
from .forms import AlunoForm

def index(request):
    total_alunos = Aluno.objects.count()
    total_cidades = Cidade.objects.count()
    total_curso = Curso.objects.count()
    context = {
        'total_alunos' : total_alunos,
        'total_cidades' : total_cidades,
        'total_cursos' : total_curso
    }
    return render(request, 'index.html', context)

class AlunoListView(ListView):
    model = Aluno
    template_name = 'listar.html'
    context_object_name= 'alunos'

class AlunoDetailView(DetailView):
    model = Aluno
    template_name = 'detalhe.html'
    context_object_name= 'aluno'

class AlunoCreateView(CreateView):
    model = Aluno
    form_class = AlunoForm
    template_name = 'form.html'
    success_url = reverse_lazy('aluno_listar')

class AlunoUpdateView(UpdateView):
    model = Aluno
    form_class = AlunoForm
    template_name = 'form.html'
    success_url = reverse_lazy('aluno_listar')

class AlunoDeleteView(DeleteView):
    model = Aluno
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('aluno_listar')
