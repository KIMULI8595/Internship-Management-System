import uuid

from django.conf import settings
from django.db import models


class BatchStatus(models.TextChoices):
    UPCOMING = "UPCOMING", "Upcoming"
    ACTIVE = "ACTIVE", "Active"
    COMPLETED = "COMPLETED", "Completed"
    CANCELLED = "CANCELLED", "Cancelled"


class Batch(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    start_date = models.DateField()

    end_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=BatchStatus.choices,
        default=BatchStatus.UPCOMING
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        return self.name



class Session(models.Model):

    name = models.CharField(
        max_length=50,
        unique=True
    )

    start_time = models.TimeField()

    end_time = models.TimeField()

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["start_time"]

    def __str__(self):
        return self.name



class InternProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="intern_profile"
    )

    student_number = models.CharField(
        max_length=50,
        unique=True
    )

    university = models.CharField(
        max_length=150
    )

    course = models.CharField(
        max_length=150
    )

    batch = models.ForeignKey(
        Batch,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    session = models.ForeignKey(
        Session,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    qr_code = models.UUIDField(
        unique=True,
        editable=False,
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    class Meta:
        ordering = ["student_number"]


    def __str__(self):
        return self.user.full_name



class ApprovalAction(models.TextChoices):

    APPROVED = "APPROVED", "Approved"
    REJECTED = "REJECTED", "Rejected"



class ApprovalRecord(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="approval_record",
    )

    action = models.CharField(
        max_length=20,
        choices=ApprovalAction.choices,
    )

    performed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="approval_actions",
    )

    reason = models.TextField(
        blank=True,
    )

    performed_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["-performed_at"]


    def __str__(self):
        return f"{self.user.full_name} - {self.action}"