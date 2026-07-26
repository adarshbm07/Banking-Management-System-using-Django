from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render
from django.contrib.auth import views as auth_views

# Home page view
def home(request):
    return render(request, 'home.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # Home page URL
    path('auth/', include('authentication.urls')),  # Authentication URLs
    path('dashboard/', include('dashboard.urls')),  # Dashboard URLs
    path('auth/login/', auth_views.LoginView.as_view(template_name='authentication/login.html'), name='login'),
    path('auth/logout/', auth_views.LogoutView.as_view(next_page='/auth/login/'), name='logout'),
    path("", include("authentication.urls")),  # ✅ Auth URLs (Contains branch_login)
    path("dashboard/", include("dashboard.urls")),  # ✅ Dashboard URLs

]
