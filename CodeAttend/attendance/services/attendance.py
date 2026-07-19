from django.db import transaction
from django.utils import timezone

from attendance.models import (
    Attendance,
    AttendanceStatus,
)

from core.exceptions import AttendanceError


class AttendanceService:

    @staticmethod
    @transaction.atomic
    def record_attendance(
        *,
        intern,
        recorded_by,
        status=AttendanceStatus.PRESENT,
    ):
        """
        Record attendance for an intern.
        """

        if intern.batch is None:
            raise AttendanceError(
                "The intern has not been assigned to a batch."
            )

        if intern.session is None:
            raise AttendanceError(
                "The intern has not been assigned to a session."
            )

        attendance_date = timezone.localdate()

        if Attendance.objects.filter(
            intern=intern,
            session=intern.session,
            attendance_date=attendance_date,
        ).exists():
            raise AttendanceError(
                "Attendance has already been recorded for this session today."
            )

        attendance = Attendance.objects.create(
            intern=intern,
            batch=intern.batch,
            session=intern.session,
            attendance_date=attendance_date,
            check_in_time=timezone.localtime().time(),
            status=status,
            recorded_by=recorded_by,
        )

        return attendance

    @staticmethod
    def mark_present(
        intern,
        recorded_by,
    ):
        return AttendanceService.record_attendance(
            intern=intern,
            recorded_by=recorded_by,
            status=AttendanceStatus.PRESENT,
        )

    @staticmethod
    def mark_late(
        intern,
        recorded_by,
    ):
        return AttendanceService.record_attendance(
            intern=intern,
            recorded_by=recorded_by,
            status=AttendanceStatus.LATE,
        )

    @staticmethod
    def mark_absent(
        intern,
        recorded_by,
    ):
        return AttendanceService.record_attendance(
            intern=intern,
            recorded_by=recorded_by,
            status=AttendanceStatus.ABSENT,
        )