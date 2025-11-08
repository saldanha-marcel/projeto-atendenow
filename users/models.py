from django.db import models
from django.contrib.auth.models import User
from departments.models import Department

class Profile(models.Model):
    ROLE_CHOICES = [
        ("client", "Cliente"),
        ("agent", "Atendente"),
        ("manager", "Gestor"),
        ("admin", "Administrador"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="client")
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    avatar = models.ImageField(upload_to="avatars/", null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"
