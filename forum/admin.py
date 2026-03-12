from django.contrib import admin
from .models import Post, Like, Comment


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'anonymous_name', 'category', 'is_pinned', 'is_approved', 'created_at')
    list_filter = ('category', 'is_pinned', 'is_approved', 'created_at')
    search_fields = ('title', 'content', 'anonymous_name')
    readonly_fields = ('created_at', 'updated_at', 'anonymous_name', 'author')
    list_editable = ('is_pinned', 'is_approved')
    ordering = ('-is_pinned', '-created_at',)
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('author')


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'post__title')
    readonly_fields = ('created_at',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'post__title', 'content')
    readonly_fields = ('created_at',)
