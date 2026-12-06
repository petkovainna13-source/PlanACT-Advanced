from django import forms

from discussions.models import Message
from planact.mixins import DisabledFieldsMixin


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3,'placeholder': 'Join the discussion...'}),
        }
        labels = {
            'text': 'Your message',
        }
        help_texts = {
            'text': 'Maximum 1000 characters.',
        }

class MessageDeleteForm(DisabledFieldsMixin,MessageForm):
    ...