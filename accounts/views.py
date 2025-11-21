from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserSignupForm, UserLoginForm
from .decorators import admin_required, agent_required, buyer_required
from properties.models import Property
from bookings.models import VisitRequest
from favorites.models import Favorite


def signup(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        form = UserSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Account created successfully! Welcome {user.username}.')
            login(request, user)
            return redirect('accounts:dashboard')
    else:
        form = UserSignupForm()
    
    return render(request, 'accounts/signup.html', {'form': form})


def user_login(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('accounts:dashboard')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()
    
    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    """User logout view"""
    if request.user.is_authenticated:
        username = request.user.username
        logout(request)
        messages.success(request, f'You have been logged out successfully. Goodbye, {username}!')
    return redirect('accounts:login')


@login_required
def dashboard(request):
    """Role-based dashboard view"""
    user = request.user
    
    if user.is_admin() or user.is_superuser:
        # Admin dashboard
        total_properties = Property.objects.count()
        total_users = user.__class__.objects.count()
        total_agents = user.__class__.objects.filter(role='agent').count()
        total_buyers = user.__class__.objects.filter(role='buyer').count()
        pending_visits = VisitRequest.objects.filter(status='pending').count()
        
        context = {
            'total_properties': total_properties,
            'total_users': total_users,
            'total_agents': total_agents,
            'total_buyers': total_buyers,
            'pending_visits': pending_visits,
        }
        return render(request, 'accounts/admin_dashboard.html', context)
    
    elif user.is_agent():
        # Agent dashboard
        my_properties = Property.objects.filter(agent=user)
        visit_requests = VisitRequest.objects.filter(agent=user).order_by('-created_at')[:10]
        pending_requests = VisitRequest.objects.filter(agent=user, status='pending').count()
        
        context = {
            'my_properties': my_properties,
            'visit_requests': visit_requests,
            'pending_requests': pending_requests,
            'total_properties': my_properties.count(),
        }
        return render(request, 'accounts/agent_dashboard.html', context)
    
    else:
        # Buyer dashboard
        my_favorites = Favorite.objects.filter(buyer=user)
        my_visits = VisitRequest.objects.filter(buyer=user).order_by('-created_at')[:10]
        
        context = {
            'my_favorites': my_favorites,
            'my_visits': my_visits,
            'favorites_count': my_favorites.count(),
        }
        return render(request, 'accounts/buyer_dashboard.html', context)
