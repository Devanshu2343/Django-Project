from django.urls import path
from . import views

app_name = 'properties'

urlpatterns = [
    path('', views.property_list, name='list'),
    path('<int:pk>/', views.property_detail, name='detail'),
    path('create/', views.property_create, name='create'),
    path('<int:pk>/update/', views.property_update, name='update'),
    path('<int:pk>/delete/', views.property_delete, name='delete'),
    path('image/<int:pk>/delete/', views.delete_image, name='delete_image'),
]

