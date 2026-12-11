
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .forms import ItemReportForm
from .models import Item, Reply, ItemMatch


# ==========================================
# REPORT A LOST OR FOUND ITEM
# ==========================================

@login_required(login_url="login")
def report_item(request):

    if request.method == "POST":
        form = ItemReportForm(request.POST, request.FILES)

        if form.is_valid():
            item = form.save(commit=False)
            item.reported_by = request.user
            item.save()

            messages.success(
                request,
                "Your item report has been submitted successfully!"
            )

            return redirect("item_list")

    else:
        form = ItemReportForm()

    return render(
        request,
        "items/item_form.html",
        {"form": form}
    )


# ==========================================
# DISPLAY ALL LOST AND FOUND ITEMS
# ==========================================

def item_list(request):

    items = Item.objects.select_related("reported_by").all()

    search_query = request.GET.get("q", "").strip()
    report_type = request.GET.get("type", "")
    category = request.GET.get("category", "")

    if search_query:
        items = items.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(location__icontains=search_query)
        )

    if report_type in ["LOST", "FOUND"]:
        items = items.filter(report_type=report_type)

    valid_categories = [
        choice[0] for choice in Item.CATEGORY_CHOICES
    ]

    if category in valid_categories:
        items = items.filter(category=category)

    items = items.order_by("-created_at")

    context = {
        "items": items,
        "search_query": search_query,
        "selected_type": report_type,
        "selected_category": category,
        "categories": Item.CATEGORY_CHOICES,
    }

    return render(
        request,
        "items/item_list.html",
        context
    )


# ==========================================
# DISPLAY INDIVIDUAL ITEM DETAILS
# ==========================================

def item_detail(request, pk):

    item = get_object_or_404(
        Item.objects.select_related("reported_by"),
        pk=pk
    )

    item_match = ItemMatch.objects.filter(
        Q(lost_item=item) | Q(found_item=item)
    ).select_related(
        "lost_item",
        "found_item",
        "suggested_by"
    ).first()
    available_lost_items = Item.objects.none()

    if (
        request.user.is_authenticated
        and item.report_type == "FOUND"
        and item.reported_by_id == request.user.id
        and item.status == "ACTIVE"
        and item_match is None
    ):
        available_lost_items = Item.objects.filter(
            report_type="LOST",
            status="ACTIVE"
        ).exclude(
            reported_by=request.user
        )

    context = {
        "item": item,
        "item_match": item_match,
        "available_lost_items": available_lost_items,
    }

    return render(
        request,
        "items/item_detail.html",
        context
    )


# ==========================================
# EDIT OWN ITEM REPORT
# ==========================================

@login_required(login_url="login")
def edit_item(request, pk):

    item = get_object_or_404(
        Item,
        pk=pk,
        reported_by=request.user
    )

    if item.status == "RESOLVED":
        messages.warning(
            request,
            "Resolved reports cannot be edited."
        )
        return redirect("item_list")

    if request.method == "POST":

        form = ItemReportForm(
            request.POST,
            request.FILES,
            instance=item
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your report has been updated successfully!"
            )

            return redirect("item_list")

    else:
        form = ItemReportForm(instance=item)

    return render(
        request,
        "items/item_form.html",
        {
            "form": form,
            "item": item,
            "edit_mode": True,
        }
    )


# ==========================================
# MARK OWN ITEM REPORT AS RESOLVED
# ==========================================

@login_required(login_url="login")
@require_POST
def resolve_item(request, pk):

    item = get_object_or_404(
        Item,
        pk=pk,
        reported_by=request.user
    )

    if item.status == "ACTIVE":

        item.status = "RESOLVED"
        item.save(update_fields=["status"])

        messages.success(
            request,
            "Your item report has been marked as resolved!"
        )

    else:
        messages.info(
            request,
            "This report is already resolved."
        )

    return redirect("item_list")


# ==========================================
# REPLY TO A LOST OR FOUND REPORT
# ==========================================

@login_required(login_url="login")
@require_POST
def post_reply(request, pk):

    item = get_object_or_404(Item, pk=pk)

    message = request.POST.get("message", "").strip()

    if not message:
        messages.error(
            request,
            "Please write a message before submitting."
        )
        return redirect("item_detail", pk=item.pk)

    if len(message) > 1000:
        messages.error(
            request,
            "Your reply cannot exceed 1000 characters."
        )
        return redirect("item_detail", pk=item.pk)

    if item.reported_by_id == request.user.id:
        messages.warning(
            request,
            "You cannot reply to your own report."
        )
        return redirect("item_detail", pk=item.pk)

    if item.status == "RESOLVED":
        messages.warning(
            request,
            "You cannot reply to a resolved report."
        )
        return redirect("item_detail", pk=item.pk)

    Reply.objects.create(
        item=item,
        sender=request.user,
        message=message
    )

    messages.success(
        request,
        "Your reply has been submitted successfully!"
    )

    return redirect("item_detail", pk=item.pk)


# ==========================================
# SUGGEST A MATCH FOR A FOUND REPORT
# ==========================================

@login_required(login_url="login")
@require_POST
def suggest_match(request, pk):

    found_item = get_object_or_404(
        Item,
        pk=pk,
        reported_by=request.user,
        report_type="FOUND"
    )

    if found_item.status != "ACTIVE":
        messages.warning(
            request,
            "Only active Found reports can be matched."
        )
        return redirect("item_detail", pk=found_item.pk)

    lost_item_id = request.POST.get("lost_item_id")

    lost_item = get_object_or_404(
        Item,
        pk=lost_item_id,
        report_type="LOST",
        status="ACTIVE"
    )

    if lost_item.reported_by_id == request.user.id:
        messages.warning(
            request,
            "You cannot suggest your own Lost report as a match."
        )
        return redirect("item_detail", pk=found_item.pk)

    # Check whether either report is already connected
    existing_match = ItemMatch.objects.filter(
        Q(lost_item=lost_item) |
        Q(found_item=found_item)
    ).exists()

    if existing_match:
        messages.warning(
            request,
            "One of these reports is already connected to another match."
        )
        return redirect("item_detail", pk=found_item.pk)

    ItemMatch.objects.create(
        lost_item=lost_item,
        found_item=found_item,
        suggested_by=request.user
    )

    messages.success(
        request,
        "Match suggested! The owner of the Lost report must confirm it."
    )

    return redirect("item_detail", pk=found_item.pk)


# ==========================================
# CONFIRM A SUGGESTED MATCH
# ==========================================

@login_required(login_url="login")
@require_POST
def confirm_match(request, match_pk):

    item_match = get_object_or_404(
        ItemMatch.objects.select_related(
            "lost_item",
            "found_item"
        ),
        pk=match_pk
    )

    # Only the owner of the Lost report can confirm
    if item_match.lost_item.reported_by_id != request.user.id:
        messages.error(
            request,
            "Only the owner of the Lost report can confirm this match."
        )
        return redirect(
            "item_detail",
            pk=item_match.lost_item.pk
        )

    if item_match.status == "CONFIRMED":
        messages.info(
            request,
            "This match has already been confirmed."
        )
        return redirect(
            "item_detail",
            pk=item_match.lost_item.pk
        )

    if (
        item_match.lost_item.status != "ACTIVE"
        or item_match.found_item.status != "ACTIVE"
    ):
        messages.warning(
            request,
            "Both reports must still be active to confirm this match."
        )
        return redirect(
            "item_detail",
            pk=item_match.lost_item.pk
        )

    # Confirm the match and resolve both reports
    item_match.status = "CONFIRMED"
    item_match.save(update_fields=["status"])

    Item.objects.filter(
        pk__in=[
            item_match.lost_item_id,
            item_match.found_item_id
        ]
    ).update(status="RESOLVED")

    messages.success(
        request,
        "Match confirmed! Both Lost and Found reports are now resolved."
    )

    return redirect(
        "item_detail",
        pk=item_match.lost_item.pk
    )
