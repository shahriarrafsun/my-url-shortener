from django.shortcuts import render, redirect
from .models import Short_Url
from django.urls import reverse
import random
from django.shortcuts import get_object_or_404
from .forms import ShortUrlForm
from django.db import IntegrityError
# Create your views here.


def home(request):
    short_url = None
    if request.method == "POST":
        form = ShortUrlForm(request.POST)
        if form.is_valid():
            short_url = form.save(commit=False)
            if not short_url.url.startswith(('http://', 'https://')):
                short_url.url = 'http://' + short_url.url
            while True:
                random_number = Short_Url.generate_random()
                if not Short_Url.objects.filter(value=random_number).exists():
                    short_url.value = random_number
                    short_url.short = Short_Url.generate_url(random_number)
                    try:
                        short_url.save()
                        break
                    except IntegrityError:
                        continue

    else:
        form = ShortUrlForm()
    context = {
        "form": form,
        "short_url": short_url,
    }
    return render(request, 'core/home.html', context)


def url_redirect(request, short_code):
    url_obj = get_object_or_404(Short_Url, short=short_code)
    return redirect(url_obj.url)
