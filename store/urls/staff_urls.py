from django.urls import path
from store.controllers.staffController.views import add_book, add_stock, staff_login, staff_logout

urlpatterns = [
    path('staff/add-book/', add_book),
    path('staff/restock/<int:book_id>/', add_stock),
    path('staff/login/', staff_login),
    path('staff/logout/', staff_logout),
]
