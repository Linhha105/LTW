from django.contrib import admin

# Register your models here.
from reviews.models import (Publisher, Contributor, Book,
          BookContributor, Review)

# Register your models here.
admin.site.register(Publisher)
admin.site.register(Contributor)
admin.site.register(Book)
admin.site.register(BookContributor)
admin.site.register(Review)