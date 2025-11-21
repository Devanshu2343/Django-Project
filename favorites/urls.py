from django.urls import path
from . import views

app_name = 'favorites'

urlpatterns = [
    path('', views.my_favorites, name='list'),
    path('add/<int:property_id>/', views.add_favorite, name='add'),
    path('remove/<int:property_id>/', views.remove_favorite, name='remove'),
]

