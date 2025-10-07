from rest_framework import serializers
from .models import Post


class PostSerializer(serializers.ModelSerializer):
    """
    Serializer para o modelo Post.

    Serializa os dados do post para JSON e vice-versa,
    seguindo a estrutura especificada no teste técnico.
    """

    class Meta:
        model = Post
        fields = ['id', 'username', 'title', 'content', 'created_datetime']
        read_only_fields = ['id', 'created_datetime']

    def validate_title(self, value):
        """
        Validação customizada para o título.
        """
        if not value or not value.strip():
            raise serializers.ValidationError("O título não pode estar vazio.")

        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "O título deve ter pelo menos 3 caracteres.")

        return value.strip()

    def validate_content(self, value):
        """
        Validação customizada para o conteúdo.
        """
        if not value or not value.strip():
            raise serializers.ValidationError(
                "O conteúdo não pode estar vazio.")

        if len(value.strip()) < 10:
            raise serializers.ValidationError(
                "O conteúdo deve ter pelo menos 10 caracteres.")

        return value.strip()

    def validate_username(self, value):
        """
        Validação customizada para o username.
        """
        if not value or not value.strip():
            raise serializers.ValidationError(
                "O username não pode estar vazio.")

        if len(value.strip()) < 2:
            raise serializers.ValidationError(
                "O username deve ter pelo menos 2 caracteres.")

        return value.strip()


class PostCreateSerializer(serializers.ModelSerializer):
    """
    Serializer específico para criação de posts.

    Não inclui campos read-only como id e created_datetime.
    """

    class Meta:
        model = Post
        fields = ['username', 'title', 'content']

    def validate_title(self, value):
        """Validação para título na criação."""
        if not value or not value.strip():
            raise serializers.ValidationError("O título não pode estar vazio.")

        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "O título deve ter pelo menos 3 caracteres.")

        return value.strip()

    def validate_content(self, value):
        """Validação para conteúdo na criação."""
        if not value or not value.strip():
            raise serializers.ValidationError(
                "O conteúdo não pode estar vazio.")

        if len(value.strip()) < 10:
            raise serializers.ValidationError(
                "O conteúdo deve ter pelo menos 10 caracteres.")

        return value.strip()

    def validate_username(self, value):
        """Validação para username na criação."""
        if not value or not value.strip():
            raise serializers.ValidationError(
                "O username não pode estar vazio.")

        if len(value.strip()) < 2:
            raise serializers.ValidationError(
                "O username deve ter pelo menos 2 caracteres.")

        return value.strip()


class PostUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer específico para atualização de posts.

    Permite apenas a atualização de title e content,
    conforme especificação do teste.
    """

    class Meta:
        model = Post
        fields = ['title', 'content']

    def validate_title(self, value):
        """Validação para título na atualização."""
        if not value or not value.strip():
            raise serializers.ValidationError("O título não pode estar vazio.")

        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "O título deve ter pelo menos 3 caracteres.")

        return value.strip()

    def validate_content(self, value):
        """Validação para conteúdo na atualização."""
        if not value or not value.strip():
            raise serializers.ValidationError(
                "O conteúdo não pode estar vazio.")

        if len(value.strip()) < 10:
            raise serializers.ValidationError(
                "O conteúdo deve ter pelo menos 10 caracteres.")

        return value.strip()
