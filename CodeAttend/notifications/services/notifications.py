from notifications.models import (
    Notification,
    NotificationType,
)


class NotificationService:


    @staticmethod
    def send_approval_notification(user):

        Notification.objects.create(

            user=user,

            notification_type=(
                NotificationType.APPROVAL
            ),

            title="Account Approved",

            message=(
                "Congratulations! "
                "Your intern account has been approved."
            ),
        )



    @staticmethod
    def send_rejection_notification(
        user,
        reason,
    ):

        Notification.objects.create(

            user=user,

            notification_type=(
                NotificationType.REJECTION
            ),

            title="Account Rejected",

            message=(
                f"Your intern application "
                f"was rejected. Reason: {reason}"
            ),
        )