#!/usr/bin/env python3
"""
Script de teste para a API CodeLeap Backend.
Demonstra o uso de todos os endpoints disponíveis.
"""

import requests
import json
import time

# URL base da API
BASE_URL = "http://localhost:8000"


def test_api_root():
    """Testa o endpoint raiz da API."""
    print("🔍 Testando endpoint raiz...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(
        f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()


def test_create_post():
    """Testa a criação de posts."""
    print("📝 Testando criação de posts...")

    posts_data = [
        {
            "username": "alice_dev",
            "title": "Desenvolvimento Web com Django",
            "content": "Django é um framework web poderoso para desenvolvimento rápido de aplicações Python. Oferece muitas funcionalidades built-in como ORM, admin interface e sistema de templates."
        },
        {
            "username": "bob_frontend",
            "title": "React vs Vue.js",
            "content": "Comparação entre React e Vue.js para desenvolvimento frontend. Ambos são excelentes opções, mas cada um tem suas particularidades e casos de uso ideais."
        },
        {
            "username": "carol_fullstack",
            "title": "API REST com Django REST Framework",
            "content": "Django REST Framework facilita muito a criação de APIs REST robustas e bem documentadas. Com serializers, viewsets e autenticação integrada."
        }
    ]

    created_posts = []
    for i, post_data in enumerate(posts_data, 1):
        response = requests.post(
            f"{BASE_URL}/careers/",
            json=post_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"Post {i} - Status: {response.status_code}")
        if response.status_code == 201:
            created_post = response.json()
            created_posts.append(created_post)
            print(f"✅ Post criado com ID: {created_post['id']}")
        else:
            print(f"❌ Erro: {response.text}")
        time.sleep(0.5)  # Pequena pausa entre requisições

    print()
    return created_posts


def test_list_posts():
    """Testa a listagem de posts."""
    print("📋 Testando listagem de posts...")
    response = requests.get(f"{BASE_URL}/careers/")
    print(f"Status: {response.status_code}")

    if response.status_code == 200:
        data = response.json()
        print(f"Total de posts: {data['count']}")
        print("Posts encontrados:")
        for post in data['results']:
            print(
                f"  - ID: {post['id']} | {post['title']} | {post['username']}")
    else:
        print(f"❌ Erro: {response.text}")
    print()


def test_get_specific_post(post_id):
    """Testa a obtenção de um post específico."""
    print(f"🔍 Testando obtenção do post ID {post_id}...")
    response = requests.get(f"{BASE_URL}/careers/{post_id}/")
    print(f"Status: {response.status_code}")

    if response.status_code == 200:
        post = response.json()
        print(f"✅ Post encontrado: {post['title']}")
        print(f"   Autor: {post['username']}")
        print(f"   Criado em: {post['created_datetime']}")
    else:
        print(f"❌ Erro: {response.text}")
    print()


def test_update_post(post_id):
    """Testa a atualização de um post."""
    print(f"✏️ Testando atualização do post ID {post_id}...")

    update_data = {
        "title": "Título Atualizado via Script",
        "content": "Este post foi atualizado através do script de teste da API. A atualização funcionou perfeitamente!"
    }

    response = requests.patch(
        f"{BASE_URL}/careers/{post_id}/",
        json=update_data,
        headers={"Content-Type": "application/json"}
    )
    print(f"Status: {response.status_code}")

    if response.status_code == 200:
        updated_post = response.json()
        print(f"✅ Post atualizado: {updated_post['title']}")
    else:
        print(f"❌ Erro: {response.text}")
    print()


def test_validation_errors():
    """Testa as validações da API."""
    print("🚫 Testando validações...")

    invalid_posts = [
        {
            "username": "a",  # Muito curto
            "title": "Teste",
            "content": "Conteúdo válido para teste"
        },
        {
            "username": "usuario_valido",
            "title": "ab",  # Muito curto
            "content": "Conteúdo válido para teste"
        },
        {
            "username": "usuario_valido",
            "title": "Título Válido",
            "content": "curto"  # Muito curto
        }
    ]

    for i, invalid_post in enumerate(invalid_posts, 1):
        response = requests.post(
            f"{BASE_URL}/careers/",
            json=invalid_post,
            headers={"Content-Type": "application/json"}
        )
        print(f"Validação {i} - Status: {response.status_code}")
        if response.status_code != 201:
            print(
                f"✅ Validação funcionou: {response.json().get('detail', 'Erro de validação')}")
        else:
            print(f"❌ Validação falhou - post foi criado incorretamente")
    print()


def test_error_handling():
    """Testa o tratamento de erros."""
    print("🚨 Testando tratamento de erros...")

    # Teste 404
    response = requests.get(f"{BASE_URL}/careers/99999/")
    print(f"404 Test - Status: {response.status_code}")
    if response.status_code == 404:
        print("✅ Erro 404 tratado corretamente")
    else:
        print(f"❌ Erro 404 não tratado: {response.text}")

    # Teste método não permitido
    response = requests.put(f"{BASE_URL}/careers/1/")
    print(f"Method Not Allowed Test - Status: {response.status_code}")
    if response.status_code == 405:
        print("✅ Método não permitido tratado corretamente")
    else:
        print(f"❌ Método não permitido não tratado: {response.text}")
    print()


def test_delete_post(post_id):
    """Testa a exclusão de um post."""
    print(f"🗑️ Testando exclusão do post ID {post_id}...")
    response = requests.delete(f"{BASE_URL}/careers/{post_id}/")
    print(f"Status: {response.status_code}")

    if response.status_code == 204:
        print("✅ Post deletado com sucesso")
    else:
        print(f"❌ Erro: {response.text}")
    print()


def main():
    """Função principal que executa todos os testes."""
    print("🚀 Iniciando testes da API CodeLeap Backend")
    print("=" * 50)

    try:
        # Teste do endpoint raiz
        test_api_root()

        # Criação de posts
        created_posts = test_create_post()

        # Listagem de posts
        test_list_posts()

        if created_posts:
            # Teste de obtenção de post específico
            test_get_specific_post(created_posts[0]['id'])

            # Teste de atualização
            test_update_post(created_posts[0]['id'])

            # Teste de validações
            test_validation_errors()

            # Teste de tratamento de erros
            test_error_handling()

            # Teste de exclusão (apenas do primeiro post)
            test_delete_post(created_posts[0]['id'])

            # Listagem final
            print("📋 Listagem final após exclusão:")
            test_list_posts()

        print("✅ Todos os testes concluídos com sucesso!")

    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar ao servidor.")
        print("   Certifique-se de que o servidor Django está rodando em http://localhost:8000")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")


if __name__ == "__main__":
    main()
