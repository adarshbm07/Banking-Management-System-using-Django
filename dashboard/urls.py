from django.urls import path
from .views import branch_dashboard, branch_data, customer_data, customer_dashboard, modify_data, fetch_branch_data, branch_logout
from django.contrib.auth.decorators import login_required
from . import views


urlpatterns = [
    path('', login_required(branch_dashboard), name='branch_dashboard'),
    path('branch_data/<str:data_type>/', login_required(branch_data), name='branch_data'),
    path("branch_data/<str:data_type>/", branch_data, name="branch_data"),  # AJAX Data Fetch
    path("data/<str:data_type>/", branch_data, name="branch_data"),
    path("modify/<str:data_type>/<str:action>/", modify_data, name="modify_data"),
    path("modify/<str:data_type>/<str:action>/<int:record_id>/", modify_data, name="modify_data_with_id"),
    path("modify/<str:data_type>/<str:action>/<int:record_id>/", modify_data, name="modify_data"),
    path("branch_data/<str:data_type>/", branch_data, name="branch_data"),
    path("branch_dashboard/", branch_dashboard, name="branch_dashboard"),
    path('dashboard/branch_data/<str:data_type>/', fetch_branch_data, name='fetch_branch_data'),
    path("branch_logout/", branch_logout, name="branch_logout"),  # Logout



    path('dashboard/customer_data/<str:data_type>/', customer_data, name='customer_data'),
    path('dashboard/branch_data/<str:data_type>/', views.branch_data, name="branch_data"),

    path('dashboard/modify/<str:data_type>/update/<str:record_id>/', views.modify_data, name="modify_data"),
    path('dashboard/modify/<str:data_type>/delete/<str:record_id>/', views.modify_data, name="delete_data"),

    path('customer_dashboard/', customer_dashboard, name='customer_dashboard'),
    path('customer_data/<str:data_type>/', customer_data, name='customer_data'),
]
