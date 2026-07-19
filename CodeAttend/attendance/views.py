from django.http import JsonResponse
from django.shortcuts import render

from interns.models import InternProfile

from attendance.services.attendance import AttendanceService

from django.shortcuts import render

from attendance.services.dashboard import AttendanceDashboardService

def scan_attendance(request, qr_code):

    try:
        intern = InternProfile.objects.get(
            qr_code=qr_code
        )

    except InternProfile.DoesNotExist:

        return JsonResponse(
            {
                "error": "Invalid QR code"
            },
            status=404
        )


    admin = intern.user if intern.user.is_superuser else None

    attendance = AttendanceService.mark_present(
        intern,
        admin,
    )

    return JsonResponse(
        {
            "message": "Attendance recorded",
            "intern": intern.user.full_name,
            "date": attendance.attendance_date,
        }
    )

def attendance_dashboard(request):

    attendance = AttendanceDashboardService.today_attendance()

    statistics = AttendanceDashboardService.statistics()

    context = {
        "attendance": attendance,
        "statistics": statistics,
    }

    return render(
        request,
        "attendance/dashboard.html",
        context
    )