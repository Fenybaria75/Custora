from django.shortcuts import render


def index(request):
    """Render the payments module overview page."""
    return render(request, "payments/index.html")
