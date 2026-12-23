from django.shortcuts import render


def home(request):
    """Render the initial AssignmentPortal public home page."""
    return render(request, "content/home.html")


def services(request):
    """Render the services overview placeholder page."""
    return render(request, "content/services.html")


def pricing(request):
    """Render the pricing overview placeholder page."""
    return render(request, "content/pricing.html")
