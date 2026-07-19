from django.db import transaction

from accounts.models import AccountStatus

from core.exceptions import InvalidApprovalError

from interns.models import (
    ApprovalAction,
    ApprovalRecord,
)

from notifications.services.notifications import NotificationService


class ApprovalService:

    @staticmethod
    @transaction.atomic
    def approve_intern(
        user,
        performed_by,
        reason="",
    ):

        if user.account_status != AccountStatus.PENDING:
            raise InvalidApprovalError(
                "Only pending interns can be approved."
            )

        user.account_status = AccountStatus.ACTIVE
        user.save(update_fields=["account_status"])

        ApprovalRecord.objects.create(
            user=user,
            action=ApprovalAction.APPROVED,
            performed_by=performed_by,
            reason=reason,
        )

        NotificationService.send_approval_notification(
            user=user,
        )

        return user

    @staticmethod
    @transaction.atomic
    def reject_intern(
        user,
        performed_by,
        reason,
    ):

        if user.account_status != AccountStatus.PENDING:
            raise InvalidApprovalError(
                "Only pending interns can be rejected."
            )

        if not reason.strip():
            raise InvalidApprovalError(
                "A rejection reason is required."
            )

        user.account_status = AccountStatus.REJECTED
        user.save(update_fields=["account_status"])

        ApprovalRecord.objects.create(
            user=user,
            action=ApprovalAction.REJECTED,
            performed_by=performed_by,
            reason=reason,
        )

        NotificationService.send_rejection_notification(
            user=user,
            reason=reason,
        )

        return user