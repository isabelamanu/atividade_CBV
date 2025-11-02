# Atividade de CRUD usando CBV

## Projeto Django de Alunos, utilizando Class-Based Views (CBV).
 
### Model apresenta 6 campos: 
- nome
- endereço
- email
- cidade
- curso 
- foto

### Apresenta CRUD completo: 
- `AlunoListView`
- `AlunoDetailView` 
- `AlunoCreateView` 
- `AlunoUpdateView`
- `AlunoDeleteView`

---

## Principais rotas e Telas referentes

### Tela inicial (index)

```python
path('', index, name='index') 
```

![Tela Inicial](imagens/index.png)

### Tela de Listagem

```python
path('alunos/', AlunoListView.as_view(), name='aluno_listar')
```

![Tela de Listagem](imagens/listar.png)

### Tela de Detalhamento

```python
path('alunos/<int:pk>/', AlunoDetailView.as_view(), name='aluno_detalhar')
```

![Tela de Detalhamento](imagens/detalhar.png)

### Tela de Cadastro

```python
path('alunos/novo/', AlunoCreateView.as_view(), name='aluno_criar')
```

![Tela de Cadastro](imagens/criar.png)

### Tela de Edição

```python
path('alunos/<int:pk>/editar/', AlunoUpdateView.as_view(), name='aluno_editar')
```

![Tela de Edição](imagens/editar.png)

### Tela de Confirmação de Deleção

```python
path('alunos/<int:pk>/remover/', AlunoDeleteView.as_view(), name='aluno_remover')
```

![Tela de Confirmação de Deleção](imagens/deletar.png)
