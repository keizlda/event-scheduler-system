from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from django.core.mail import send_mail
from django.conf import settings

from .models import Event
from .serializers import EventSerializer


class EventViewSet(viewsets.ModelViewSet):

    serializer_class = EventSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Event.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):

        event = serializer.save(
            user=self.request.user
        )

        # SEND EMAIL
        send_mail(
            subject='Event Created',
            message=f'Your event \"{event.title}\" has been scheduled.',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[
                self.request.user.email
            ],
            fail_silently=False,
        )