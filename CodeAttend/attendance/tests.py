from django.http import JsonResponse

from interns.models import InternProfile

from attendance.services.attendance import AttendanceService

from accounts.models import User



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


    admin = User.objects.filter(
        is_superuser=True
    ).first()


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