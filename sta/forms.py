from django import forms
from .models import Entry


# Formulaire pour créer un journal
class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ["title", "content", "image"]

# Formulaire pour modifier un journal
class EntryUpdateForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ["title", "content", "image"]