import os
import sys
import django
import random

# Ensure project root is on sys.path so Django settings can be imported
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookstore_code.settings')
django.setup()

from store.models.book.models import Category, Book, Rating
from store.models.customer.models import Customer
from store.models.order.models import Cart, CartItem, Order, Payment, Shipping

print('Seeding sample data...')

# Clear some data (be careful)
Category.objects.all().delete()
Book.objects.all().delete()
Rating.objects.all().delete()
Customer.objects.all().delete()
Cart.objects.all().delete()
Order.objects.all().delete()
Payment.objects.all().delete()
Shipping.objects.all().delete()

# Create categories (more realistic)
cats = ['Literature', 'Science Fiction', 'Computer Science', 'History', 'Romance', 'Philosophy', 'Business']
cat_objs = []
for c in cats:
    cat_objs.append(Category.objects.create(type=c))

# Create books with more realistic author names
authors = [
    'Haruki Murakami', 'Jane Austen', 'George Orwell', 'Yuval Noah Harari',
    'J.K. Rowling', 'Robert C. Martin', 'Isaac Asimov', 'Agatha Christie'
]
books = []
for i in range(1, 31):
    b = Book.objects.create(
        title=f'Book {i}',
        author=random.choice(authors),
        price=round(random.uniform(50000, 300000), 2),
        stock_quantity=random.randint(1, 100),
        category=random.choice(cat_objs)
    )
    books.append(b)

# Create customers
customers = []
for i in range(1, 6):
    c = Customer.objects.create(name=f'Customer{i}', email=f'user{i}@example.com', password='secret')
    customers.append(c)

# Create random ratings
for _ in range(60):
    book = random.choice(books)
    cust = random.choice(customers)
    score = random.randint(1,5)
    Rating.objects.create(book=book, customer_id=cust.id, score=score)

# Create a few carts and orders
for c in customers:
    cart = Cart.objects.create(customer=c, is_active=True)
    # add 1-4 items
    for _ in range(random.randint(1,4)):
        b = random.choice(books)
        CartItem.objects.create(cart=cart, book=b, quantity=random.randint(1,3))

    # optionally create an order (simulate checkout for some customers)
    if random.random() < 0.6:
        # total approximate
        items = CartItem.objects.filter(cart=cart)
        total = sum(i.book.price * i.quantity for i in items)
        order = Order.objects.create(customer=c, total_price=total, status='completed')
        Payment.objects.create(order=order, method_name=random.choice(['COD','Credit Card']), status='completed')
        Shipping.objects.create(order=order, method_name='Standard', fee=30000)
        cart.is_active = False
        cart.save()

print('Seeding complete.')
