from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from apps.accounts.permissions import IsVolunteer
from .models import VolunteerProfile
from .serializers import VolunteerProfileSerializer

class MyVolunteerProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = VolunteerProfileSerializer
    permission_classes = [IsAuthenticated, IsVolunteer]
    def get_object(self):
        return VolunteerProfile.objects.get(user=self.request.user)
