from .models import Short_Url
from django import forms


class ShortUrlForm(forms.ModelForm):
    class Meta:
        model = Short_Url
        fields = ['url']
