from django import forms
from .models import Publisher
from .models import Review


class PublisherForm(forms.ModelForm):
    class Meta:
        model = Publisher
        fields = "__all__"

class SearchForm(forms.Form):
    SEARCH_IN_CHOICES = [
        ('title', 'Title'),
        ('contributor', 'Contributor'),
    ]
    search = forms.CharField(
        required=False, min_length=3, label='Search',
        widget=forms.TextInput(attrs={'placeholder': 'Type at least 3 characters'})
    )
    search_in = forms.ChoiceField(choices=SEARCH_IN_CHOICES, required=True, label='Search in')

class ReviewForm(forms.ModelForm):
    rating = forms.IntegerField(min_value=0, max_value=5)

    class Meta:
        model = Review
        exclude = ("date_edited", "book")