# 🚀 Quick Start - CodeLeap Backend

## Instalação e Execução Rápida

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Configurar banco de dados

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Executar servidor

```bash
python manage.py runserver
```

### 4. Testar API

```bash
# Teste completo
python test_api.py

# Ou teste manual com curl
curl http://localhost:8000/
```

## 📋 Endpoints Principais

- **GET** `/` - Informações da API
- **GET** `/careers/` - Listar posts
- **POST** `/careers/` - Criar post
- **GET** `/careers/{id}/` - Obter post específico
- **PATCH** `/careers/{id}/` - Atualizar post
- **DELETE** `/careers/{id}/` - Deletar post

## 🔧 Admin Interface

Acesse `http://localhost:8000/admin/` para gerenciar posts via interface administrativa.

## ✅ Status dos Testes

Todos os endpoints foram testados e estão funcionando corretamente:

- ✅ Criação de posts
- ✅ Listagem com paginação
- ✅ Obtenção de post específico
- ✅ Atualização parcial (PATCH)
- ✅ Exclusão de posts
- ✅ Validações de dados
- ✅ Tratamento de erros (404, 400, 405)
- ✅ Ordenação por data de criação
- ✅ CORS configurado

## 📊 Estrutura de Dados

```json
{
  "id": "number",
  "username": "string",
  "created_datetime": "datetime",
  "title": "string",
  "content": "string"
}
```

## 🎯 Conformidade com Especificações

✅ Todas as especificações do teste técnico foram implementadas:

- Estrutura de dados conforme especificado
- Endpoints com URLs corretas (`/careers/`)
- Métodos HTTP corretos (GET, POST, PATCH, DELETE)
- Validações apropriadas
- Ordenação por data de criação (mais recente primeiro)
- Tratamento de erros adequado
- CORS configurado para frontend
