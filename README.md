# Django Real Estate Web Application

A complete, production-ready Django Real Estate Web Application with full authentication, role-based access control, property management, favorites system, and property visit booking features.

## Features

### 1. User Roles & Authentication
- **Admin**: Manage all users, properties, and access Django Admin Panel
- **Property Agent**: Add, edit, update, and delete their own properties; manage visit requests
- **Buyer**: View properties, save favorites, request property visits

### 2. Property Management
- Full CRUD operations for properties (Admin + Agents)
- Multiple image uploads per property
- Property types (Apartment, House, Villa, etc.)
- Property status (Available, Sold, Rented)
- Advanced search and filtering:
  - Price range (min/max)
  - Property type
  - Bedrooms count
  - Location/Address
  - Status

### 3. Property Pages
- **Listing Page**: Paginated property listings with search filters
- **Detail Page**: 
  - Image gallery with carousel
  - Agent profile information
  - Google Maps integration (requires API key)
  - Favorite/Unfavorite functionality
  - Visit request button

### 4. Booking / Visit Scheduling System
- Buyers can request visits for any property
- Agents can accept or decline visit requests
- Email notifications for:
  - New visit request
  - Accepted request
  - Declined request

### 5. Favorites / Wishlist System
- Buyers can add/remove properties from favorites
- Dedicated favorites page with pagination

### 6. Admin Panel
- Enhanced Django Admin with:
  - List filters
  - Search bars
  - Custom ordering
  - Field grouping
  - Bulk actions

## Project Structure

```
Django CA Project/
├── accounts/              # User authentication and management
│   ├── models.py         # Custom User model with roles
│   ├── views.py          # Authentication views and dashboards
│   ├── forms.py          # Signup and login forms
│   ├── decorators.py     # Role-based access control decorators
│   └── admin.py          # Admin configuration
├── properties/           # Property management
│   ├── models.py         # Property, PropertyImage, PropertyType models
│   ├── views.py          # Property CRUD and listing views
│   ├── forms.py          # Property forms
│   └── admin.py          # Admin configuration
├── bookings/             # Visit scheduling
│   ├── models.py         # VisitRequest model
│   ├── views.py          # Booking views
│   ├── forms.py          # Visit request form
│   └── admin.py          # Admin configuration
├── favorites/            # Favorites system
│   ├── models.py         # Favorite model
│   ├── views.py          # Favorites views
│   └── admin.py          # Admin configuration
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── accounts/         # Authentication templates
│   ├── properties/       # Property templates
│   ├── bookings/         # Booking templates
│   └── favorites/        # Favorites templates
├── static/               # Static files (CSS, JS, images)
├── media/                # User uploaded files
│   ├── profile_pictures/
│   └── property_images/
├── realestate/          # Project settings
│   ├── settings.py       # Django settings
│   └── urls.py          # Main URL configuration
└── manage.py            # Django management script
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Navigate to Project Directory
```bash
cd "/Users/devanshu/Desktop/Django CA Project"
```

### Step 2: Create Virtual Environment (if not already created)
```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment
**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### Step 7: Create Property Types (Optional)
You can create property types through the Django admin panel or use the management command:
```bash
python manage.py create_property_types
```

This will create default property types: Apartment, House, Villa, Condo, Townhouse, and Studio.

### Step 8: Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Configuration

### Google Maps API Key
To enable Google Maps on property detail pages:

1. Get a Google Maps API key from [Google Cloud Console](https://console.cloud.google.com/)
2. Enable "Maps Embed API"
3. Edit `templates/properties/detail.html` and replace `YOUR_GOOGLE_MAPS_API_KEY` with your actual API key

### Email Configuration
For production, update email settings in `realestate/settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
```

Currently, the app uses console email backend for development (emails print to console).

### Static and Media Files
- Static files are served from `static/` directory
- Media files (uploads) are stored in `media/` directory
- In production, configure your web server (Nginx/Apache) to serve these files

## Usage Guide

### Creating User Accounts

1. **Sign Up**: Navigate to `/accounts/signup/` and create an account
   - Choose role: Property Agent or Buyer
   - Admin accounts must be created via Django admin or shell

2. **Login**: Use `/accounts/login/` to access your dashboard

### For Property Agents

1. **Add Property**: 
   - Login as agent
   - Click "Add Property" in navigation
   - Fill in property details and upload images
   - Save

2. **Manage Properties**:
   - View your properties from dashboard
   - Edit or delete from property detail page

3. **Handle Visit Requests**:
   - View requests in "Visit Requests" section
   - Accept or decline requests
   - Buyers will be notified via email

### For Buyers

1. **Browse Properties**:
   - View all properties on listing page
   - Use filters to narrow down search
   - Click property to view details

2. **Save Favorites**:
   - Click "Add to Favorites" on property detail page
   - View all favorites in "Favorites" section

3. **Request Visits**:
   - Click "Request Visit" on property detail page
   - Select preferred date and time
   - Submit request
   - Agent will be notified and can accept/decline

### For Admins

1. **Access Admin Panel**: Navigate to `/admin/`
2. **Manage All Data**:
   - Users (create, edit, delete)
   - Properties (all properties)
   - Visit requests
   - Favorites
   - Property types

## Database Schema

### User Model
- username, email, password
- role (admin/agent/buyer)
- phone_number, profile_picture, bio
- is_email_verified

### Property Model
- title, description, price
- address, latitude, longitude
- property_type (ForeignKey)
- status (available/sold/rented)
- bedrooms, bathrooms, size
- agent (ForeignKey to User)
- created_at, updated_at

### PropertyImage Model
- property (ForeignKey)
- image (ImageField)
- caption, is_primary
- created_at

### VisitRequest Model
- buyer, agent, property (ForeignKeys)
- preferred_date, preferred_time
- message, status (pending/accepted/declined)
- created_at, updated_at

### Favorite Model
- buyer, property (ForeignKeys)
- created_at

## Security Best Practices

1. **Role-Based Access Control**: Decorators ensure users can only access authorized pages
2. **CSRF Protection**: All forms include CSRF tokens
3. **File Upload Security**: ImageField validates file types
4. **Password Validation**: Django's built-in validators
5. **SQL Injection Protection**: Django ORM prevents SQL injection
6. **XSS Protection**: Django templates auto-escape by default

## Production Deployment Checklist

- [ ] Set `DEBUG = False` in settings.py
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up proper database (PostgreSQL recommended)
- [ ] Configure static files serving (WhiteNoise or web server)
- [ ] Set up media files serving
- [ ] Configure email backend (SMTP)
- [ ] Set up Google Maps API key
- [ ] Use environment variables for sensitive data
- [ ] Set up SSL/HTTPS
- [ ] Configure logging
- [ ] Set up backup strategy
- [ ] Run `python manage.py collectstatic`

## Technologies Used

- **Django 5.2.8**: Web framework
- **Pillow**: Image processing
- **Bootstrap 5**: Frontend framework
- **django-crispy-forms**: Form rendering
- **SQLite**: Default database (can be changed to PostgreSQL/MySQL)

## License

This project is provided as-is for educational and development purposes.

## Support

For issues or questions, please refer to Django documentation or create an issue in the project repository.

