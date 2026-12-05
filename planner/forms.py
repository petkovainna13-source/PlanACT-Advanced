from django import forms
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils import timezone
from django.utils.functional import empty
from django.views.generic import DeleteView

from activities.forms import ActivityFilterBaseForm
from planact.mixins import DisabledFieldsMixin
from planner.models import ActivityPlan


class ActivityPickerForm(ActivityFilterBaseForm):
    ...

class ActivityPlanForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user",None)

        super().__init__(*args, **kwargs)
        if user is not None:
            self.fields['shared_with'].queryset=self.fields['shared_with'].queryset.exclude(pk=user.pk)

    class Meta:
        model = ActivityPlan
        fields = ['title','date','activities','visibility','shared_with']
        widgets = {
            'title': forms.TextInput(),
            'date': forms.DateInput(attrs={'type':'date','format':'%d/%m/%Y'}),
            'activities': forms.CheckboxSelectMultiple(),
            'visibility': forms.RadioSelect(),
            'shared_with': forms.SelectMultiple(),
        }

        labels={
            'title':'Plan Title',
            'date':'Planned Date',
            'activities':'Choose Activities',
            'visibility':'Who can see the plan?',
            'shared_with':'Share with',
        }
        help_texts={
            'activities':'Select at least one activity.',
            'visibility':'Choose your plan\'s visibility.',
            'shared_with':'Select users if your plan is shared.',
        }

    def clean_date(self):
        date=self.cleaned_data['date']

        if date<timezone.localdate():
            raise forms.ValidationError("The planned date cannot be in the past.")
        return date

    def clean(self):
        cleaned_data=super().clean()
        visibility=self.cleaned_data.get('visibility')
        shared_with=self.cleaned_data.get('shared_with')

        if visibility==ActivityPlan.VISIBILITY.SHARED and not shared_with:
            raise forms.ValidationError("Please select at least one user to share your plan with.")

        if visibility==ActivityPlan.VISIBILITY.PUBLIC or visibility==ActivityPlan.VISIBILITY.PRIVATE:
            self.cleaned_data['shared_with']=[]

        return cleaned_data

class ActivityPlanDeleteForm(DisabledFieldsMixin, ActivityPlanForm):
    ...
