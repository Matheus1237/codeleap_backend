from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.http import Http404

from .models import Post
from .serializers import PostSerializer, PostCreateSerializer, PostUpdateSerializer


class PostViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gerenciar posts.

    Implementa todas as operações CRUD conforme especificação:
    - GET /careers/ - Lista todos os posts
    - POST /careers/ - Cria um novo post
    - GET /careers/{id}/ - Obtém um post específico
    - PATCH /careers/{id}/ - Atualiza um post específico
    - DELETE /careers/{id}/ - Deleta um post específico
    """
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def get_serializer_class(self):
        """
        Retorna o serializer apropriado baseado na ação.
        """
        if self.action == 'create':
            return PostCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return PostUpdateSerializer
        return PostSerializer

    def list(self, request, *args, **kwargs):
        """
        Lista todos os posts.

        GET /careers/
        Retorna lista paginada de posts ordenados por data de criação (mais recente primeiro).
        """
        try:
            queryset = self.get_queryset()
            page = self.paginate_queryset(queryset)

            if page is not None:
                serializer = self.get_serializer(page, many=True)
                return self.get_paginated_response(serializer.data)

            serializer = self.get_serializer(queryset, many=True)
            return Response({
                'count': queryset.count(),
                'results': serializer.data
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                'error': 'Erro interno do servidor',
                'detail': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def create(self, request, *args, **kwargs):
        """
        Cria um novo post.

        POST /careers/
        Body: {"username": "string", "title": "string", "content": "string"}
        """
        try:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid(raise_exception=True):
                post = serializer.save()
                response_serializer = PostSerializer(post)
                return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({
                'error': 'Erro ao criar post',
                'detail': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, pk=None, *args, **kwargs):
        """
        Retorna um post específico.

        GET /careers/{id}/
        """
        try:
            post = get_object_or_404(Post, pk=pk)
            serializer = self.get_serializer(post)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Http404:
            return Response({
                'error': 'Post não encontrado',
                'detail': f'Não existe post com id {pk}'
            }, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({
                'error': 'Erro interno do servidor',
                'detail': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def partial_update(self, request, pk=None, *args, **kwargs):
        """
        Atualiza parcialmente um post (PATCH).

        PATCH /careers/{id}/
        Body: {"title": "string", "content": "string"}

        Não permite alterar id, username ou created_datetime.
        """
        try:
            post = get_object_or_404(Post, pk=pk)
            serializer = self.get_serializer(
                post, data=request.data, partial=True)

            if serializer.is_valid(raise_exception=True):
                updated_post = serializer.save()
                response_serializer = PostSerializer(updated_post)
                return Response(response_serializer.data, status=status.HTTP_200_OK)

        except Http404:
            return Response({
                'error': 'Post não encontrado',
                'detail': f'Não existe post com id {pk}'
            }, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({
                'error': 'Erro ao atualizar post',
                'detail': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None, *args, **kwargs):
        """
        Deleta um post.

        DELETE /careers/{id}/
        Retorna status 204 (No Content) em caso de sucesso.
        """
        try:
            post = get_object_or_404(Post, pk=pk)
            post.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Http404:
            return Response({
                'error': 'Post não encontrado',
                'detail': f'Não existe post com id {pk}'
            }, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({
                'error': 'Erro ao deletar post',
                'detail': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def update(self, request, pk=None, *args, **kwargs):
        """
        Atualização completa (PUT) - não permitida conforme especificação.
        """
        return Response({
            'error': 'Método não permitido',
            'detail': 'Use PATCH para atualizações parciais'
        }, status=status.HTTP_405_METHOD_NOT_ALLOWED)
