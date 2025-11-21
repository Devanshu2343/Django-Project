from django.contrib import admin
from .models import VisitRequest


@admin.register(VisitRequest)
class VisitRequestAdmin(admin.ModelAdmin):
    list_display = ('buyer', 'agent', 'property', 'preferred_date', 'preferred_time', 'status', 'created_at')
    list_filter = ('status', 'preferred_date', 'created_at')
    search_fields = ('buyer__username', 'buyer__email', 'agent__username', 'agent__email', 'property__title')
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'preferred_date'
    
    fieldsets = (
        ('Visit Information', {
            'fields': ('buyer', 'agent', 'property', 'preferred_date', 'preferred_time', 'message', 'status')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['accept_requests', 'decline_requests']
    
    def accept_requests(self, request, queryset):
        for visit_request in queryset.filter(status='pending'):
            visit_request.accept()
        self.message_user(request, f'{queryset.count()} visit request(s) accepted.')
    accept_requests.short_description = 'Accept selected visit requests'
    
    def decline_requests(self, request, queryset):
        for visit_request in queryset.filter(status='pending'):
            visit_request.decline()
        self.message_user(request, f'{queryset.count()} visit request(s) declined.')
    decline_requests.short_description = 'Decline selected visit requests'
