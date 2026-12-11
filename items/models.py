
from django.conf import settings
from django.db import models


class Item(models.Model):

    REPORT_TYPE_CHOICES = [
        ("LOST", "Lost"),
        ("FOUND", "Found"),
    ]

    CATEGORY_CHOICES = [
        ("ELECTRONICS", "Electronics"),
        ("BOOKS", "Books & Stationery"),
        ("ID_CARDS", "ID Cards"),
        ("CLOTHING", "Clothing"),
        ("ACCESSORIES", "Accessories"),
        ("BAGS", "Bags"),
        ("KEYS", "Keys"),
        ("OTHER", "Other"),
    ]

    STATUS_CHOICES = [
        ("ACTIVE", "Active"),
        ("RESOLVED", "Resolved"),
    ]

    name = models.CharField(max_length=255)

    report_type = models.CharField(
        max_length=10,
        choices=REPORT_TYPE_CHOICES
    )

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="ACTIVE"
    )

    reported_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reported_items"
    )

    image = models.ImageField(
        upload_to="items/",
        blank=True,
        null=True
    )

    location = models.CharField(max_length=255)

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.report_type})"


class Reply(models.Model):

    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name="replies"
    )

    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="item_replies"
    )

    message = models.TextField(max_length=1000)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reply by {self.sender} on {self.item.name}"


class ItemMatch(models.Model):

    STATUS_CHOICES = [
        ("PENDING", "Pending Confirmation"),
        ("CONFIRMED", "Confirmed"),
    ]

    lost_item = models.OneToOneField(
        Item,
        on_delete=models.CASCADE,
        related_name="lost_match"
    )

    found_item = models.OneToOneField(
        Item,
        on_delete=models.CASCADE,
        related_name="found_match"
    )

    suggested_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="suggested_matches"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.lost_item.name} matched with {self.found_item.name}"
