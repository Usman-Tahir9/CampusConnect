
from django.urls import path
from . import views

urlpatterns = [
    # Display all reports
    path("", views.item_list, name="item_list"),

    # Create a new report
    path("report/", views.report_item, name="report_item"),

    # View report details
    path("<int:pk>/", views.item_detail, name="item_detail"),

    # Edit your own report
    path("<int:pk>/edit/", views.edit_item, name="edit_item"),

    # Mark your own report as resolved
    path("<int:pk>/resolve/", views.resolve_item, name="resolve_item"),

    path("<int:pk>/reply/", views.post_reply, name="post_reply"),
]
