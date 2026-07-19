from django.urls import path

from .views import scan_attendance

from .views import attendance_dashboard

urlpatterns = [

    path(
        "scan/<uuid:qr_code>/",
        scan_attendance,
        name="scan-attendance",
    ),

     path(
        "dashboard/",
        attendance_dashboard,
        name="attendance-dashboard",
    ),


]