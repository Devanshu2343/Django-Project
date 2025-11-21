from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Favorite
from accounts.decorators import buyer_required
from properties.models import Property


@login_required
@buyer_required
def add_favorite(request, property_id):
    """Add property to favorites"""
    property_obj = get_object_or_404(Property, pk=property_id)
    
    favorite, created = Favorite.objects.get_or_create(
        buyer=request.user,
        property=property_obj
    )
    
    if created:
        messages.success(request, 'Property added to favorites!')
    else:
        messages.info(request, 'Property is already in your favorites.')
    
    return redirect('properties:detail', pk=property_id)


@login_required
@buyer_required
def remove_favorite(request, property_id):
    """Remove property from favorites"""
    property_obj = get_object_or_404(Property, pk=property_id)
    
    try:
        favorite = Favorite.objects.get(buyer=request.user, property=property_obj)
        favorite.delete()
        messages.success(request, 'Property removed from favorites.')
    except Favorite.DoesNotExist:
        messages.info(request, 'Property was not in your favorites.')
    
    return redirect('properties:detail', pk=property_id)


@login_required
@buyer_required
def my_favorites(request):
    """Buyer's favorites page"""
    favorites = Favorite.objects.filter(buyer=request.user).order_by('-created_at')
    
    # Pagination
    paginator = Paginator(favorites, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'favorites/list.html', {'page_obj': page_obj})
