from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('property/<int:property_id>/request/', views.request_visit, name='request_visit'),
    path('my-visits/', views.my_visits, name='my_visits'),
    path('agent-visits/', views.agent_visits, name='agent_visits'),
    path('<int:visit_id>/accept/', views.accept_visit, name='accept_visit'),
    path('<int:visit_id>/decline/', views.decline_visit, name='decline_visit'),
]

