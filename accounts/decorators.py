from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages


def role_required(allowed_roles):
    """
    Decorator to check if user has required role(s)
    Usage: @role_required(['admin', 'agent'])
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                messages.error(request, 'Please login to access this page.')
                return redirect('accounts:login')
            
            user_role = request.user.role
            if user_role not in allowed_roles and not request.user.is_superuser:
                messages.error(request, 'You do not have permission to access this page.')
                return redirect('accounts:dashboard')
            
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def admin_required(view_func):
    """Decorator to check if user is admin"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Please login to access this page.')
            return redirect('accounts:login')
        
        if not (request.user.is_admin() or request.user.is_superuser):
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('accounts:dashboard')
        
        return view_func(request, *args, **kwargs)
    return wrapper


def agent_required(view_func):
    """Decorator to check if user is agent"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Please login to access this page.')
            return redirect('accounts:login')
        
        if not (request.user.is_agent() or request.user.is_superuser):
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('accounts:dashboard')
        
        return view_func(request, *args, **kwargs)
    return wrapper


def buyer_required(view_func):
    """Decorator to check if user is buyer"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Please login to access this page.')
            return redirect('accounts:login')
        
        if not (request.user.is_buyer() or request.user.is_superuser):
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('accounts:dashboard')
        
        return view_func(request, *args, **kwargs)
    return wrapper

