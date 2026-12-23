from django.shortcuts import render


def index(request):
    """Render the contact enquiries module overview page."""
    return render(request, "contact/index.html")
