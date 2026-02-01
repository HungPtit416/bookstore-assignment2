from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('store.urls.book_urls')),
    path('', include('store.urls.order_urls')),
    path('', include('store.urls.customer_urls')),
    path('', include('store.urls.staff_urls')),
]

