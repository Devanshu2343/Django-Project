from django.contrib import admin
from .models import Favorite


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('buyer', 'property', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('buyer__username', 'buyer__email', 'property__title')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
