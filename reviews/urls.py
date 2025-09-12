# from django.contrib import admin
# from django.urls import path
# from . import views
# urlpatterns = [
#     path('', views.welcome_view, name='welcome_view'),
# ]

# from django.urls import path
# from . import views
# urlpatterns = [
#     path('books/', views.book_list, name='book_list'),
# ]

from django.urls import path
from . import views
urlpatterns = [
     path('books/', views.book_list, name='book_list'),
     path("books/<int:id>/", views.book_detail, name="book_detail"),
]

# from reviews.admin import admin_site
# import reviews.views
# from django.urls import include, path
# urlpatterns = [
#     path("admin/", admin_site.urls),
#     path("book-search", reviews.views.book_search),
#     path("", include("reviews.urls")),
# ]