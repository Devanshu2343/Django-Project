from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse

User = get_user_model()


class Favorite(models.Model):
    """Favorites/Wishlist model"""
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites', limit_choices_to={'role': 'buyer'})
    property = models.ForeignKey('properties.Property', on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Favorite'
        verbose_name_plural = 'Favorites'
        ordering = ['-created_at']
        unique_together = ['buyer', 'property']
    
    def __str__(self):
        return f"{self.buyer.username} favorited {self.property.title}"
