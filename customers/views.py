from django.shortcuts import render


def index(request):
    """Render the customer accounts module overview page."""
    return render(request, "customers/index.html")
