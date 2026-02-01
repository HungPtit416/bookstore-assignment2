from django.shortcuts import render, redirect
from store.models.book.models import Book, Rating, Category
from store.models.order.models import Order
from django.db.models import Avg, Q, Count
from django.db.models.functions import Round


def book_list(request):
    q = request.GET.get('q', '').strip()
    category_id = request.GET.get('category', '').strip()
    
    books = Book.objects.all()
    
    if category_id:
        books = books.filter(category_id=category_id)
    
    if q:
        books = books.filter(
            Q(title__icontains=q) | Q(author__icontains=q) | Q(category__type__icontains=q)
        )

    books = books.annotate(
        avg_rating=Round(Avg('rating__score'), 1),
        rating_count=Count('rating')
    )

    categories = Category.objects.all()

    return render(request, 'book/list.html', {
        'books': books, 
        'query': q, 
        'categories': categories,
        'selected_category': category_id
    })


def rate_book(request, book_id):
    if request.method != 'POST':
        return redirect('/books/')

    customer_id = request.session.get('customer_id')
    if not customer_id:
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            from django.http import JsonResponse
            return JsonResponse({'error': 'Not logged in'}, status=401)
        return redirect('/login/?next=' + request.META.get('HTTP_REFERER', '/books/'))

    try:
        score = float(request.POST.get('score', 0))
    except ValueError:
        score = 0

    if score <= 0:
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            from django.http import JsonResponse
            return JsonResponse({'error': 'Invalid score'}, status=400)
        return redirect(request.POST.get('next') or '/books/')

    # Create a new rating each time (allows multiple ratings from same customer)
    Rating.objects.create(
        book_id=book_id, 
        customer_id=customer_id, 
        score=score
    )

    # If AJAX request, return JSON
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        from django.http import JsonResponse
        from django.db.models import Avg, Count
        from django.db.models.functions import Round
        
        book = Book.objects.annotate(
            avg_rating=Round(Avg('rating__score'), 1),
            rating_count=Count('rating')
        ).get(id=book_id)
        
        return JsonResponse({
            'success': True,
            'avg_rating': float(book.avg_rating) if book.avg_rating else None,
            'rating_count': book.rating_count
        })

    return redirect(request.POST.get('next') or '/books/')


def recommend_books(request):
    # personalized recommendations: if customer has order history, recommend
    customer_id = request.session.get('customer_id')
    if customer_id:
        # recommend based on categories of books this customer rated
        rated_books = Rating.objects.filter(customer_id=customer_id).values_list('book_id', flat=True)
        if rated_books:
            cats = Book.objects.filter(id__in=rated_books).values_list('category', flat=True)
            books = Book.objects.filter(category__in=cats).exclude(id__in=rated_books)
            books = books.annotate(
                avg_rating=Round(Avg('rating__score'), 1),
                rating_count=Count('rating')
            ).order_by('-avg_rating')[:8]
            if books:
                return render(request, 'book/recommend.html', {'books': books})

    # simple popularity-based fallback
    books = Book.objects.annotate(
        avg_rating=Round(Avg('rating__score'), 1),
        rating_count=Count('rating')
    ).order_by('-avg_rating')[:8]
    return render(request, 'book/recommend.html', {'books': books})