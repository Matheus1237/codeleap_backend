from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """
    Configuração do admin para o modelo Post.
    """
    list_display = ['id', 'title', 'username',
                    'created_datetime', 'content_preview']
    list_filter = ['created_datetime', 'username']
    search_fields = ['title', 'content', 'username']
    ordering = ['-created_datetime']
    readonly_fields = ['created_datetime']

    fieldsets = (
        ('Informações Básicas', {
            'fields': ('username', 'title')
        }),
        ('Conteúdo', {
            'fields': ('content',)
        }),
        ('Metadados', {
            'fields': ('created_datetime',),
            'classes': ('collapse',)
        }),
    )

    def content_preview(self, obj):
        """
        Retorna uma prévia do conteúdo do post.
        """
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Preview do Conteúdo'
