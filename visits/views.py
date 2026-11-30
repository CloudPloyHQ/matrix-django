from django.db import connection
from django.http import HttpResponse

from .models import Visit


def index(request):
    return HttpResponse("<h1>cloudploy-matrix-django</h1>")


def health(request):
    return HttpResponse("ok", content_type="text/plain")


def db(request):
    Visit.objects.create()
    return HttpResponse(
        f"visits={Visit.objects.count()} engine={connection.vendor}", content_type="text/plain"
    )
