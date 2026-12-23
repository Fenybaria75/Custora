from django.shortcuts import render


def index(request):
    """Render the assignment orders module overview page."""
    return render(request, "orders/index.html")
