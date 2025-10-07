from django.db import models
from django.utils import timezone


class Post(models.Model):
    """
    Modelo para representar posts do sistema.

    Estrutura de dados conforme especificação:
    - id: número (auto-gerado pelo Django)
    - username: string
    - created_datetime: datetime
    - title: string
    - content: string
    """
    username = models.CharField(
        max_length=100,
        help_text="Nome do usuário que criou o post"
    )
    title = models.CharField(
        max_length=200,
        help_text="Título do post"
    )
    content = models.TextField(
        help_text="Conteúdo do post"
    )
    created_datetime = models.DateTimeField(
        default=timezone.now,
        help_text="Data e hora de criação do post"
    )

    class Meta:
        ordering = ['-created_datetime']  # Ordenação por mais recente primeiro
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'

    def __str__(self):
        return f"{self.title} - {self.username}"
