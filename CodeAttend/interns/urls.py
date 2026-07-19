from django.urls import path

from .views import intern_qr


urlpatterns = [

    path(
        "qr/<int:intern_id>/",
        intern_qr,
        name="intern-qr",
    ),

]