from django.contrib import admin

from .models import *

# @admin.register(Author)
# class AurhorAdmin(admin.ModelAdmin):
#     list_display = ('firstname','lastname')
#     list_filter = ('username',)
#     search_fields = ('firstname','lastname','username')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','is_active')
    list_filter = ('is_active',)

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title','category','author')
    list_filter = ('author','category')
    search_fields = ('title','desc','author')

