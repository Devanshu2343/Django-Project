from django.contrib import admin
from .models import Property, PropertyImage, PropertyType


class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1
    fields = ('image', 'caption', 'is_primary')


@admin.register(PropertyType)
class PropertyTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'agent', 'property_type', 'price', 'status', 'bedrooms', 'bathrooms', 'created_at')
    list_filter = ('status', 'property_type', 'is_featured', 'created_at')
    search_fields = ('title', 'description', 'address', 'agent__username', 'agent__email')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [PropertyImageInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'agent', 'property_type')
        }),
        ('Location', {
            'fields': ('address', 'latitude', 'longitude')
        }),
        ('Property Details', {
            'fields': ('price', 'bedrooms', 'bathrooms', 'size', 'status', 'is_featured')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    list_display = ('property', 'image', 'is_primary', 'created_at')
    list_filter = ('is_primary', 'created_at')
    search_fields = ('property__title', 'caption')
