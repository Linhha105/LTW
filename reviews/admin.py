from django.contrib import admin

# Register your models here.
from reviews.models import (Publisher, Contributor, Book,
                            BookContributor, Review)


class BookAdmin(admin.ModelAdmin):
    search_fields = ('title', 'isbn')
    date_hierarchy = 'publication_date'
    list_display = ('title', 'isbn13')
    list_filter = ('publisher', 'publication_date')

    @admin.display(ordering='isbn', description='ISBN-13',
                   empty_value='-/-')
    def isbn13(self, obj):
        """ '9780316769174' => '978-0-31-676917-4' """
        return "{}-{}-{}-{}-{}".format(obj.isbn[0:3],
                                       obj.isbn[3:4], obj.isbn[4:6], obj.isbn[6:12],
                                       obj.isbn[12:13])

class ReviewAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Linkage", {"fields": ("creator", "book")}),
        ("Review content", {"fields": ("content", "rating")}),
    )

# Register your models here.
admin.site.register(Publisher)
admin.site.register(Contributor)
admin.site.register(Book, BookAdmin)
admin.site.register(BookContributor)
admin.site.register(Review, ReviewAdmin)
