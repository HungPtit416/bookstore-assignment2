from django.urls import path
from store.controllers.orderController.views import add_to_cart, checkout, view_cart, remove_item

urlpatterns = [
    path('add/<int:book_id>/', add_to_cart),
    path('remove/<int:item_id>/', remove_item),
    path('cart/', view_cart),
    path('checkout/', checkout),

]
