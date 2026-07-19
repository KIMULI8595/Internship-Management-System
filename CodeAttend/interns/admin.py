from django.contrib import admin, messages
from django.urls import path
from django.shortcuts import redirect
from django.utils.html import format_html
from .forms import InternRejectionForm
from django.shortcuts import (
    redirect,
    render,
    get_object_or_404,
)

from .models import (
    Batch,
    Session,
    InternProfile,
)

from .services.approval import ApprovalService

from core.exceptions import InvalidApprovalError


@admin.register(Batch)
class BatchAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "start_date",
        "end_date",
        "status",
    )

    list_filter = (
        "status",
    )



@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "start_time",
        "end_time",
        "is_active",
    )

    list_filter = (
        "is_active",
    )



@admin.register(InternProfile)
class InternProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "student_number",
        "university",
        "batch",
        "session",
        "account_status",
        "approval_button",
    )


    list_filter = (
        "batch",
        "session",
        "user__account_status",
    )


    search_fields = (
        "student_number",
        "user__email",
        "user__first_name",
        "user__last_name",
    )


    def account_status(self, obj):
        return obj.user.account_status


    account_status.short_description = "Status"



    def get_urls(self):

        urls = super().get_urls()

        custom_urls = [

            path(
                "<int:intern_id>/approve/",
                self.admin_site.admin_view(
                    self.approve_intern
                ),
                name="approve-intern",
            ),

            path(
                "<int:intern_id>/reject/",
                self.admin_site.admin_view(
                    self.reject_intern
                ),
                name="reject-intern",
            ),

        ]

        return custom_urls + urls



    def approval_button(self, obj):

        if obj.user.account_status == "PENDING":

            return format_html(
                '<a class="button" href="{}">Approve</a>'
                '&nbsp;'
                '<a class="button" href="{}">Reject</a>',
                f"{obj.id}/approve/",
                f"{obj.id}/reject/",
            )

        return "-"

    approval_button.short_description = "Actions"



    def approve_intern(
        self,
        request,
        intern_id,
    ):

        try:

            intern = InternProfile.objects.get(
                id=intern_id
            )


            ApprovalService.approve_intern(
                user=intern.user,
                performed_by=request.user,
                reason="Approved from admin panel."
            )


            self.message_user(
                request,
                "Intern approved successfully.",
                level=messages.SUCCESS,
            )


        except InternProfile.DoesNotExist:

            self.message_user(
                request,
                "Intern profile does not exist.",
                level=messages.ERROR,
            )


        except InvalidApprovalError as error:

            self.message_user(
                request,
                str(error),
                level=messages.ERROR,
            )


        return redirect(
            request.META.get(
                "HTTP_REFERER",
                "../"
            )
        )

    def reject_intern(self, request, intern_id):
        intern = get_object_or_404(InternProfile, id=intern_id)

        if request.method == "POST":
            form = InternRejectionForm(request.POST)
            if form.is_valid():
                try:
                    ApprovalService.reject_intern(
                        user=intern.user,
                        performed_by=request.user,
                        reason=form.cleaned_data["reason"],
                    )
                    self.message_user(
                        request,
                        "Intern rejected successfully.",
                        level=messages.SUCCESS,
                    )
                except InvalidApprovalError as error:
                    self.message_user(
                        request,
                        str(error),
                        level=messages.ERROR,
                    )
                return redirect(
                    request.META.get("HTTP_REFERER", "../")
                )
        else:
            form = InternRejectionForm()

        context = {
            "title": "Reject Intern",
            "intern": intern,
            "form": form,
            "opts": self.model._meta,
        }
        return render(
            request,
            "interns/admin/interns/reject_intern.html",
            context,
        )