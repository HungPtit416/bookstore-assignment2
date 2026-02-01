from django.urls import path
from store.controllers.customerController.views import login_view, logout_view

urlpatterns = [
    path('login/', login_view, name='customer_login'),
    path('logout/', logout_view, name='customer_logout'),
]
