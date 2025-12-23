from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model

User = get_user_model()

class ApprovedBackend(ModelBackend):
    def user_can_authenticate(self, user):
        # لازم يكون account فعال + موافق عليه
        return super().user_can_authenticate(user) and getattr(user, "is_approved", False)