from django import forms

from planact.mixins import DisabledFieldsMixin
from reviews.models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']

        widgets = {
            'rating': forms.RadioSelect(choices=((1,'★☆☆☆☆ - Poor'),
                                                 (2,'★★☆☆☆ - Fair'),
                                                 (3,'★★★☆☆ - Good'),
                                                 (4,'★★★★☆ - Very good'),
                                                 (5,'★★★★★ - Excellent'))),
            'comment': forms.Textarea(attrs={'rows':4, 'placeholder':'Tell us about your experience...'}),
        }

        labels = {
            'rating':'Your Rating',
            'comment':'Your Experience',
        }

        help_texts = {
            "rating": 'Choose a rating from 1 to 5.',
            "comment": 'Optional. Maximum 1000 characters.',

        }

class ReviewDeleteForm(DisabledFieldsMixin,ReviewForm):
    ...