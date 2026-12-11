
from django.contrib import admin
from .models import Claim


@admin.register(Claim)
class ClaimAdmin(admin.ModelAdmin):

    list_display = (
        'item',
        'claimed_by',
        'status',
        'created_at'
    )

    list_filter = ('status',)
    search_fields = (
        'item__name',
        'claimed_by__username'
    )
