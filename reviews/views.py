from django.shortcuts import render, get_object_or_404, redirect
from .models import Book, Contributor, Publisher
from .forms import PublisherForm
from django.contrib import messages


def publisher_edit(request, pk=None):
    if pk is not None:
        publisher = get_object_or_404(Publisher, pk=pk)
    else:
        publisher = None

    if request.method == "POST":
        form = PublisherForm(request.POST, instance=publisher)
        if form.is_valid():
            updated_publisher = form.save()
            if publisher is None:
                messages.success(request, f'Publisher "{updated_publisher}" was created.')
            else:
                messages.success(request, f'Publisher "{updated_publisher}" was updated.')
            return redirect("publisher_edit", updated_publisher.pk)
    else:
        form = PublisherForm(instance=publisher)

    return render(request, "reviews/instance-form.html", {
        "method": request.method,
        "form": form,
        "instance": publisher,  # 🔹 thêm instance
        "model_type": "Publisher"
    })


from django.utils import timezone
from .models import Book, Review
from .forms import ReviewForm


def review_edit(request, book_pk, review_pk=None):
    book = get_object_or_404(Book, pk=book_pk)

    review = None
    if review_pk is not None:
        review = get_object_or_404(Review, pk=review_pk, book=book)

    if request.method == "POST":
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            obj = form.save(commit=False)  # cần gắn book thủ công
            obj.book = book
            if review is not None:
                obj.date_edited = timezone.now()
            obj.save()

            messages.success(
                request,
                f'Review for "{book.title}" ' + ('updated' if review else 'created') + '.'
            )
            return redirect("book_detail", book.pk)
    else:
        form = ReviewForm(instance=review)
        context = {
            "form": form,
            "instance": review,  # để instance-form.html biết Create/Save
            "model_type": "Review",
            "related_model_type": "Book",  # bài yêu cầu hiển thị info đối tượng liên quan
            "related_instance": book,
        }
        return render(request, "reviews/instance-form.html", context)

    return render(
        request,
        "reviews/instance-form.html",
        {
            "form": form,
            "instance": review,  # None nếu tạo mới
            "model_type": "Review",  # để hiện New/Editing Review
            "related_model_type": "Book",  # để show For Book ...
            "related_instance": book,
        },
    )


from django.shortcuts import render
from .models import Book, Contributor
from .forms import SearchForm


def book_search(request):
    form = SearchForm(request.GET or None)
    search_text = ""
    books = []

    if form.is_valid():
        search_text = form.cleaned_data.get('search')
        search_in = form.cleaned_data.get('search_in', 'title')

        if search_text:  # chỉ tìm nếu có nhập từ khóa
            if search_in == 'title':
                books = Book.objects.filter(title__icontains=search_text)

            elif search_in == 'contributor':
                # tìm contributors theo first_names hoặc last_names
                contributors = (
                        Contributor.objects.filter(first_names__icontains=search_text) |
                        Contributor.objects.filter(last_names__icontains=search_text)
                )
                # lấy sách từ contributors tìm được
                books = Book.objects.filter(contributors__in=contributors).distinct()

    context = {
        "form": form,
        "search_text": search_text,
        "books": books,
    }
    return render(request, "reviews/search_results.html", context)


from django.shortcuts import render, get_object_or_404
from .models import Book, Review  # Review chỉ cần nếu bạn dùng ở nơi khác
import math


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    reviews = book.reviews.all().order_by('-date_created')

    overall_rating = reviews.aggregate(avg_rating=Avg('rating'))['avg_rating']

    if overall_rating is not None:
        overall_rating = round(overall_rating)
    else:
        overall_rating = 0

    context = {
        "book": book,
        "reviews": reviews,
        "book_rating": overall_rating,
    }
    return render(request, 'reviews/book_detail.html', context)


from django.db.models import Avg, Count
from django.shortcuts import render
from .models import Book


def book_list(request):
    books = (
        Book.objects
        .annotate(
            overall_rating=Avg('reviews__rating'),       # trung bình rating
            number_of_reviews=Count('reviews', distinct=True)  # tổng review
        )
    )

    # Làm tròn về số nguyên để dùng trong template
    for b in books:
        b.overall_rating = round(b.overall_rating) if b.overall_rating is not None else 0
    return render(request, 'reviews/book_list.html', {'book_list': books})
