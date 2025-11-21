from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import VisitRequest
from .forms import VisitRequestForm
from accounts.decorators import buyer_required, agent_required
from properties.models import Property


@login_required
@buyer_required
def request_visit(request, property_id):
    """Buyer requests a property visit"""
    property_obj = get_object_or_404(Property, pk=property_id)
    
    # Check if already requested
    existing_request = VisitRequest.objects.filter(
        buyer=request.user,
        property=property_obj,
        status='pending'
    ).first()
    
    if existing_request:
        messages.info(request, 'You already have a pending visit request for this property.')
        return redirect('properties:detail', pk=property_id)
    
    if request.method == 'POST':
        form = VisitRequestForm(request.POST)
        if form.is_valid():
            visit_request = form.save(commit=False)
            visit_request.buyer = request.user
            visit_request.agent = property_obj.agent
            visit_request.property = property_obj
            visit_request.save()
            messages.success(request, 'Visit request submitted successfully! The agent will be notified.')
            return redirect('bookings:my_visits')
    else:
        form = VisitRequestForm()
    
    return render(request, 'bookings/request_visit.html', {
        'form': form,
        'property': property_obj
    })


@login_required
@buyer_required
def my_visits(request):
    """Buyer's visit requests"""
    visits = VisitRequest.objects.filter(buyer=request.user).order_by('-created_at')
    
    # Pagination
    paginator = Paginator(visits, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'bookings/my_visits.html', {'page_obj': page_obj})


@login_required
@agent_required
def agent_visits(request):
    """Agent's received visit requests"""
    visits = VisitRequest.objects.filter(agent=request.user).order_by('-created_at')
    
    # Filter by status if provided
    status_filter = request.GET.get('status')
    if status_filter:
        visits = visits.filter(status=status_filter)
    
    # Pagination
    paginator = Paginator(visits, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'bookings/agent_visits.html', {'page_obj': page_obj})


@login_required
@agent_required
def accept_visit(request, visit_id):
    """Agent accepts a visit request"""
    visit_request = get_object_or_404(VisitRequest, pk=visit_id, agent=request.user)
    
    if visit_request.status != 'pending':
        messages.error(request, 'This visit request has already been processed.')
        return redirect('bookings:agent_visits')
    
    visit_request.accept()
    messages.success(request, 'Visit request accepted! Both you and the buyer have been notified.')
    return redirect('bookings:agent_visits')


@login_required
@agent_required
def decline_visit(request, visit_id):
    """Agent declines a visit request"""
    visit_request = get_object_or_404(VisitRequest, pk=visit_id, agent=request.user)
    
    if visit_request.status != 'pending':
        messages.error(request, 'This visit request has already been processed.')
        return redirect('bookings:agent_visits')
    
    visit_request.decline()
    messages.success(request, 'Visit request declined. The buyer has been notified.')
    return redirect('bookings:agent_visits')
