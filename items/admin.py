
from django.contrib import admin
from .models import Item, Reply, ItemMatch


# ==========================================
# ITEM ADMIN
# ==========================================

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "report_type",
        "category",
        "status",
        "reported_by",
        "created_at",
    )

    list_filter = (
        "report_type",
        "category",
        "status",
    )

    search_fields = (
        "name",
        "location",
        "description",
        "reported_by__username",
    )

    readonly_fields = ("created_at",)

    list_select_related = ("reported_by",)


# ==========================================
# REPLY ADMIN
# ==========================================

@admin.register(Reply)
class ReplyAdmin(admin.ModelAdmin):

    list_display = (
        "item",
        "sender",
        "created_at",
    )

    search_fields = (
        "item__name",
        "sender__username",
        "message",
    )

    list_filter = (
        "created_at",
    )

    readonly_fields = ("created_at",)

    list_select_related = ("item", "sender")


# ==========================================
# ITEM MATCH ADMIN
# ==========================================

@admin.register(ItemMatch)
class ItemMatchAdmin(admin.ModelAdmin):

    list_display = (
        "lost_item",
        "found_item",
        "suggested_by",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "created_at",
    )

    search_fields = (
        "lost_item__name",
        "found_item__name",
        "suggested_by__username",
    )

    readonly_fields = ("created_at",)

    list_select_related = (
        "lost_item",
        "found_item",
        "suggested_by",
    )
