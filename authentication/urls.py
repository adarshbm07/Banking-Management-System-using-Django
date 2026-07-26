from django.urls import path, include
from . import views
from .views import branch_login, customer_login, customer_dashboard, customer_data, customer_logout, branch_logout, branch_dashboard, branch_data, modify_data



urlpatterns = [

    path("branch_dashboard/", views.branch_dashboard, name="branch_dashboard"),  # Branch Dashboard
    path("branch_data/<str:data_type>/", views.branch_data, name="branch_data"),
    path("branch_login/", branch_login, name="branch_login"),  # Login page
    path("branch_logout/", branch_logout, name="branch_logout"),  # Logout
    path("branch_dashboard/", branch_dashboard, name="branch_dashboard"),
    path("branch_data/<str:data_type>/", branch_data, name="branch_data"),
    path("modify_data/<str:data_type>/<str:action>/", modify_data, name="modify_data"),
    path("modify_data/<str:data_type>/<str:action>/<int:record_id>/", modify_data, name="modify_data_with_id"),



    path("customer_login/", customer_login, name="customer_login"),
    path('customer_dashboard/', customer_dashboard, name='customer_dashboard'),
    path('customer_data/<str:data_type>/', customer_data, name='customer_data'),
    path('dashboard/', include('dashboard.urls')),
    path('logout/', customer_logout, name='customer_logout'),
]
