from django.contrib import admin

from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        "intern",
        "attendance_date",
        "session",
        "status",
        "check_in_time",
        "recorded_by",
    )

    list_filter = (
        "attendance_date",
        "status",
        "batch",
        "session",
    )

    search_fields = (
        "intern__user__email",
        "intern__student_number",
        "intern__user__first_name",
        "intern__user__last_name",
    )