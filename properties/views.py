from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Property, PropertyImage, PropertyType
from .forms import PropertyForm, PropertySearchForm
from accounts.decorators import admin_required, agent_required
from favorites.models import Favorite


def property_list(request):
    """Property listing page with search and filters"""
    properties = Property.objects.all()
    form = PropertySearchForm(request.GET)
    
    # Apply filters
    if form.is_valid():
        search = form.cleaned_data.get('search')
        min_price = form.cleaned_data.get('min_price')
        max_price = form.cleaned_data.get('max_price')
        property_type = form.cleaned_data.get('property_type')
        bedrooms = form.cleaned_data.get('bedrooms')
        status = form.cleaned_data.get('status')
        location = form.cleaned_data.get('location')
        
        if search:
            properties = properties.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(address__icontains=search)
            )
        
        if min_price:
            properties = properties.filter(price__gte=min_price)
        
        if max_price:
            properties = properties.filter(price__lte=max_price)
        
        if property_type:
            properties = properties.filter(property_type=property_type)
        
        if bedrooms:
            properties = properties.filter(bedrooms__gte=bedrooms)
        
        if status:
            properties = properties.filter(status=status)
        
        if location:
            properties = properties.filter(address__icontains=location)
    
    # Pagination
    paginator = Paginator(properties, 12)  # Show 12 properties per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get property types for filter dropdown
    property_types = PropertyType.objects.all()
    
    context = {
        'page_obj': page_obj,
        'form': form,
        'property_types': property_types,
    }
    
    return render(request, 'properties/list.html', context)


def property_detail(request, pk):
    """Property detail page"""
    property_obj = get_object_or_404(Property, pk=pk)
    images = property_obj.images.all()
    is_favorited = False
    
    if request.user.is_authenticated and request.user.is_buyer():
        is_favorited = Favorite.objects.filter(buyer=request.user, property=property_obj).exists()
    
    context = {
        'property': property_obj,
        'images': images,
        'is_favorited': is_favorited,
    }
    
    return render(request, 'properties/detail.html', context)


@login_required
@agent_required
def property_create(request):
    """Create new property (Agent only)"""
    if request.method == 'POST':
        form = PropertyForm(request.POST)
        if form.is_valid():
            property_obj = form.save(commit=False)
            property_obj.agent = request.user
            property_obj.save()
            
            # Handle multiple image uploads
            images = request.FILES.getlist('images')
            for image in images:
                PropertyImage.objects.create(property=property_obj, image=image)
            
            messages.success(request, 'Property created successfully!')
            return redirect('properties:detail', pk=property_obj.pk)
    else:
        form = PropertyForm()
    
    return render(request, 'properties/form.html', {'form': form, 'action': 'Create'})


@login_required
def property_update(request, pk):
    """Update property (Agent - own properties only, Admin - all)"""
    property_obj = get_object_or_404(Property, pk=pk)
    
    # Check permissions
    if not (request.user.is_admin() or (request.user.is_agent() and property_obj.agent == request.user)):
        messages.error(request, 'You do not have permission to edit this property.')
        return redirect('properties:detail', pk=pk)
    
    if request.method == 'POST':
        form = PropertyForm(request.POST, instance=property_obj)
        if form.is_valid():
            form.save()
            
            # Handle additional image uploads
            images = request.FILES.getlist('images')
            for image in images:
                PropertyImage.objects.create(property=property_obj, image=image)
            
            messages.success(request, 'Property updated successfully!')
            return redirect('properties:detail', pk=property_obj.pk)
    else:
        form = PropertyForm(instance=property_obj)
    
    images = property_obj.images.all()
    return render(request, 'properties/form.html', {
        'form': form,
        'property': property_obj,
        'images': images,
        'action': 'Update'
    })


@login_required
def property_delete(request, pk):
    """Delete property (Agent - own properties only, Admin - all)"""
    property_obj = get_object_or_404(Property, pk=pk)
    
    # Check permissions
    if not (request.user.is_admin() or (request.user.is_agent() and property_obj.agent == request.user)):
        messages.error(request, 'You do not have permission to delete this property.')
        return redirect('properties:detail', pk=pk)
    
    if request.method == 'POST':
        property_obj.delete()
        messages.success(request, 'Property deleted successfully!')
        return redirect('properties:list')
    
    return render(request, 'properties/delete_confirm.html', {'property': property_obj})


@login_required
def delete_image(request, pk):
    """Delete property image"""
    image = get_object_or_404(PropertyImage, pk=pk)
    property_obj = image.property
    
    # Check permissions
    if not (request.user.is_admin() or (request.user.is_agent() and property_obj.agent == request.user)):
        messages.error(request, 'You do not have permission to delete this image.')
        return redirect('properties:detail', pk=property_obj.pk)
    
    if request.method == 'POST':
        image.delete()
        messages.success(request, 'Image deleted successfully!')
    
    return redirect('properties:update', pk=property_obj.pk)
