from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import (
    index,
    AlunoListView, AlunoDetailView,
    AlunoCreateView, AlunoUpdateView, AlunoDeleteView
)

urlpatterns = [
    path('', index, name='index'),
    path('alunos/', AlunoListView.as_view(), name='aluno_listar'), 
    path('alunos/<int:pk>/', AlunoDetailView.as_view(), name='aluno_detalhar'),
    path('alunos/novo/', AlunoCreateView.as_view(), name='aluno_criar'),
    path('alunos/<int:pk>/editar/', AlunoUpdateView.as_view(), name='aluno_editar'),
    path('alunos/<int:pk>/remover/', AlunoDeleteView.as_view(), name='aluno_remover'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
