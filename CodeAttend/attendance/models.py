from django.conf import settings
from django.db import models

from interns.models import (
    Batch,
    Session,
    InternProfile,
)


class AttendanceStatus(models.TextChoices):
    PRESENT = "PRESENT", "Present"
    LATE = "LATE", "Late"
    ABSENT = "ABSENT", "Absent"


class Attendance(models.Model):

    intern = models.ForeignKey(
        InternProfile,
        on_delete=models.CASCADE,
        related_name="attendance_records",
    )

    batch = models.ForeignKey(
        Batch,
        on_delete=models.PROTECT,
    )

    session = models.ForeignKey(
        Session,
        on_delete=models.PROTECT,
    )

    attendance_date = models.DateField()

    check_in_time = models.TimeField(
        null=True,
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=AttendanceStatus.choices,
        default=AttendanceStatus.PRESENT,
    )

    recorded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="recorded_attendance",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["-attendance_date", "-check_in_time"]

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "intern",
                    "attendance_date",
                    "session",
                ],
                name="unique_daily_attendance",
            )
        ]

    def __str__(self):
        return (
            f"{self.intern.user.full_name} "
            f"- {self.attendance_date}"
        )