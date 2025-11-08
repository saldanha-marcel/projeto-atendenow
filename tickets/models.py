from django.db import models
from django.contrib.auth.models import User
from departments.models import Department

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name

class CustomField(models.Model):
    FIELD_TYPES = [
        ("text", "Texto"),
        ("number", "Número"),
        ("date", "Data"),
        ("select", "Seleção"),
    ]

    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    label = models.CharField(max_length=100)
    field_type = models.CharField(max_length=20, choices=FIELD_TYPES)
    required = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.category.name} - {self.label}"

class Ticket(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tickets_opened")
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="tickets_assigned")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=20, default="Aberto")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"[#{self.id}] {self.title}"

class TicketFieldValue(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE)
    custom_field = models.ForeignKey(CustomField, on_delete=models.CASCADE)
    value = models.TextField()

    def __str__(self):
        return f"{self.ticket} - {self.custom_field.label}: {self.value}"
