from django.shortcuts import render, redirect
from store.models.book.models import Book, Category
from store.models.staff.models import Staff
from django.contrib.auth.hashers import check_password


def add_stock(request, book_id):
    book = Book.objects.get(id=book_id)
    book.stock_quantity += 10
    book.save()
    return redirect('/books/')


def add_book(request):
    # Simple staff-only form: expects session['staff_id'] to be set for protection
    staff_id = request.session.get('staff_id')
    if not staff_id:
        return redirect('/staff/login/')

    if request.method == 'POST':
        # Validate input and show form errors on the page
        title = (request.POST.get('title') or '').strip()
        author = (request.POST.get('author') or '').strip()
        price_raw = request.POST.get('price')
        stock_raw = request.POST.get('stock_quantity')
        category_id = request.POST.get('category')

        errors = {}

        if not title:
            errors['title'] = 'Title is required.'
        if not author:
            errors['author'] = 'Author is required.'

        try:
            price = float(price_raw)
            if price < 0:
                errors['price'] = 'Price must be >= 0.'
        except Exception:
            errors['price'] = 'Enter a valid price.'

        try:
            stock = int(stock_raw)
            if stock < 0:
                errors['stock_quantity'] = 'Stock must be >= 0.'
        except Exception:
            errors['stock_quantity'] = 'Enter a valid integer for stock.'

        category = None
        if category_id:
            try:
                category = Category.objects.get(id=category_id)
            except Category.DoesNotExist:
                errors['category'] = 'Selected category does not exist.'
        else:
            errors['category'] = 'Please choose a category.'

        if errors:
            categories = Category.objects.all()
            context = {
                'categories': categories,
                'errors': errors,
                'form': {
                    'title': title,
                    'author': author,
                    'price': price_raw,
                    'stock_quantity': stock_raw,
                    'category_id': category_id,
                },
            }
            return render(request, 'staff/add_book.html', context)

        book = Book.objects.create(
            title=title,
            author=author,
            price=price,
            stock_quantity=stock,
            category=category,
        )
        return redirect('/books/')

    categories = Category.objects.all()
    return render(request, 'staff/add_book.html', {'categories': categories})


def staff_login(request):
    # very simple staff login by name
    if request.method == 'POST':
        name = (request.POST.get('name') or '').strip()
        password = request.POST.get('password') or ''
        staff = Staff.objects.filter(name__iexact=name).first()
        if staff and staff.password:
            if check_password(password, staff.password):
                request.session['staff_id'] = staff.id
                # after login go to the shared home page first
                next_url = request.GET.get('next') or '/books/'
                return redirect(next_url)
            return render(request, 'staff/login.html', {'error': 'Invalid credentials.', 'name': name})

        return render(request, 'staff/login.html', {'error': 'Invalid staff name or password.', 'name': name})

    return render(request, 'staff/login.html')


def staff_logout(request):
    request.session.pop('staff_id', None)
    return redirect('/books/')
