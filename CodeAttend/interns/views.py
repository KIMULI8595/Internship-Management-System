from django.http import HttpResponse

from .services.qr import QRService
from .models import InternProfile


def intern_qr(request, intern_id):

    intern = InternProfile.objects.get(
        id=intern_id
    )

    qr_image = QRService.generate_qr(
        intern
    )

    return HttpResponse(
        qr_image,
        content_type="image/png"
    )