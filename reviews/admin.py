from django.contrib import admin

# Register your models here.
from reviews.models import (Publisher, Contributor, Book,
                            BookContributor, Review)


class BookAdmin(admin.ModelAdmin):
    date_hierarchy = 'publication_date'
    list_display = ('title', 'isbn13', 'has_isbn')
    list_filter = ('publisher', 'publication_date')

    @admin.display(ordering='isbn', description='ISBN-13',
                   empty_value='-/-')
    def isbn13(self, obj):
        """ '9780316769174' => '978-0-31-676917-4' """
        return "{}-{}-{}-{}-{}".format(obj.isbn[0:3],
                                       obj.isbn[3:4], obj.isbn[4:6], obj.isbn[6:12],
                                       obj.isbn[12:13])

    @admin.display(boolean=True, description='Has ISBN', )
    def has_isbn(self, obj):
        """ '9780316769174' => True """
        return bool(obj.isbn)

# @admin.register(Contributor)
# class ContributorAdmin(admin.ModelAdmin):
#     list_display = ('display_name',)
#     ordering = ('last_names', 'first_names')
#     search_fields = ('last_names', 'first_names')
#
#     def display_name(self, obj):
#         return obj.initialled_name()
#     display_name.short_description = 'CONTRIBUTOR'

@admin.register(Contributor)
class ContributorAdmin(admin.ModelAdmin):
    # Hiển thị 2 cột đúng yêu cầu
    list_display = ('last_names', 'first_names')

    # Cho phép sắp xếp theo Last rồi First
    ordering = ('last_names', 'first_names')

    # Ô search: '^' = startswith (tương đương __startswith)
    # => gõ "Sa" sẽ trả về "Salinger", ...
    search_fields = ('^last_names', 'first_names')

    # Bộ lọc bên phải theo Last Names
    list_filter = ('last_names',)


# Register your models here.
admin.site.register(Publisher)
admin.site.register(Book, BookAdmin)
admin.site.register(BookContributor)
admin.site.register(Review)
