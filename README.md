# CodeLeap Backend API

Backend Django com Django REST Framework para o teste técnico da CodeLeap.

## 🚀 Funcionalidades

- ✅ API REST completa para gerenciamento de posts
- ✅ Operações CRUD (Create, Read, Update, Delete)
- ✅ Paginação automática
- ✅ Ordenação por data de criação (mais recente primeiro)
- ✅ Validações de dados
- ✅ CORS configurado para frontend
- ✅ Documentação completa da API
- ✅ Interface administrativa do Django

## 📋 Estrutura de Dados

### Post

```json
{
  "id": "number",
  "username": "string",
  "created_datetime": "datetime",
  "title": "string",
  "content": "string"
}
```

## 🛠️ Instalação e Configuração

### Pré-requisitos

- Python 3.8+
- pip

### 1. Clone o repositório

```bash
git clone <repository-url>
cd codeleap-backend
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure o banco de dados

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Crie um superusuário (opcional)

```bash
python manage.py createsuperuser
```

### 5. Execute o servidor

```bash
python manage.py runserver
```

O servidor estará disponível em `http://localhost:8000`

## 📚 Documentação da API

### Base URL

```
http://localhost:8000
```

### Endpoints Disponíveis

#### 1. Informações da API

- **GET** `/` - Informações sobre a API e endpoints disponíveis

#### 2. Posts

##### Listar todos os posts

- **GET** `/careers/`
- **Resposta:** Lista paginada de posts
- **Ordenação:** Por data de criação (mais recente primeiro)

```json
{
  "count": 10,
  "next": "http://localhost:8000/careers/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "username": "joao_silva",
      "title": "Meu primeiro post",
      "content": "Este é o conteúdo do meu primeiro post...",
      "created_datetime": "2024-01-15T10:30:00Z"
    }
  ]
}
```

##### Criar um novo post

- **POST** `/careers/`
- **Body:**

```json
{
  "username": "joao_silva",
  "title": "Título do Post",
  "content": "Conteúdo do post aqui..."
}
```

- **Resposta:** 201 Created com dados do post criado

##### Obter um post específico

- **GET** `/careers/{id}/`
- **Resposta:** Dados do post específico

##### Atualizar um post

- **PATCH** `/careers/{id}/`
- **Body:**

```json
{
  "title": "Novo título",
  "content": "Novo conteúdo"
}
```

- **Nota:** Não é possível alterar `id`, `username` ou `created_datetime`

##### Deletar um post

- **DELETE** `/careers/{id}/`
- **Resposta:** 204 No Content

## 🔧 Configurações

### CORS

O CORS está configurado para permitir requisições de:

- `http://localhost:3000`
- `http://127.0.0.1:3000`
- `http://localhost:5173`
- `http://127.0.0.1:5173`

### Paginação

- **Tamanho da página:** 10 posts por página
- **Parâmetro:** `?page=N` para navegar entre páginas

### Validações

- **Username:** Mínimo 2 caracteres, não pode estar vazio
- **Title:** Mínimo 3 caracteres, não pode estar vazio
- **Content:** Mínimo 10 caracteres, não pode estar vazio

## 🧪 Testando a API

### Usando cURL

#### Listar posts

```bash
curl -X GET http://localhost:8000/careers/
```

#### Criar post

```bash
curl -X POST http://localhost:8000/careers/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "test_user",
    "title": "Teste de Post",
    "content": "Este é um post de teste para verificar se a API está funcionando corretamente."
  }'
```

#### Atualizar post

```bash
curl -X PATCH http://localhost:8000/careers/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Título Atualizado",
    "content": "Conteúdo atualizado do post."
  }'
```

#### Deletar post

```bash
curl -X DELETE http://localhost:8000/careers/1/
```

### Usando Postman

1. Importe a coleção de requisições
2. Configure a base URL como `http://localhost:8000`
3. Teste todos os endpoints

## 🏗️ Arquitetura

### Estrutura do Projeto

```
codeleap-backend/
├── codeleap_backend/          # Configurações do projeto
│   ├── __init__.py
│   ├── settings.py           # Configurações Django
│   ├── urls.py              # URLs principais
│   └── wsgi.py
├── posts/                    # App principal
│   ├── __init__.py
│   ├── admin.py             # Interface administrativa
│   ├── models.py            # Modelo Post
│   ├── serializers.py       # Serializers DRF
│   ├── views.py             # ViewSets
│   └── urls.py              # URLs da app
├── requirements.txt         # Dependências
├── README.md               # Documentação
└── manage.py               # Script de gerenciamento Django
```

### Padrões Utilizados

- **Clean Architecture:** Separação clara entre modelos, serializers e views
- **DRF ViewSets:** Uso de ViewSets para operações CRUD
- **Serializers específicos:** Diferentes serializers para create, update e list
- **Tratamento de erros:** Respostas padronizadas para diferentes tipos de erro
- **Validações:** Validações customizadas nos serializers

## 🚀 Deploy

### Produção

Para deploy em produção:

1. Configure variáveis de ambiente
2. Altere `DEBUG=False` no settings
3. Configure `ALLOWED_HOSTS` adequadamente
4. Use um banco de dados de produção (PostgreSQL recomendado)
5. Configure servidor web (Nginx + Gunicorn)

### Docker (Opcional)

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
RUN python manage.py migrate
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## 📝 Licença

Este projeto foi desenvolvido para o teste técnico da CodeLeap.

## 👨‍💻 Desenvolvido por

Desenvolvido seguindo as especificações do teste técnico da CodeLeap, implementando boas práticas de desenvolvimento Django/DRF.
