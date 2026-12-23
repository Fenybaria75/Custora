from django.shortcuts import render


MANAGED_AREAS = [
    {"name": "Customers", "description": "Manage customer accounts, contact details, and access status."},
    {"name": "Orders", "description": "Review assignment orders, deadlines, attached files, and progress."},
    {"name": "Payments", "description": "Track payment records, verification statuses, and invoices."},
    {"name": "Enquiries", "description": "Handle incoming contact enquiries and customer support messages."},
    {"name": "Services", "description": "Configure assignment services shown on the public website."},
    {"name": "Pricing", "description": "Maintain pricing plans and rate rules for assignment orders."},
]


def index(request):
    """Render the web admin dashboard module overview page."""
    return render(request, "dashboard/index.html", {"managed_areas": MANAGED_AREAS})
