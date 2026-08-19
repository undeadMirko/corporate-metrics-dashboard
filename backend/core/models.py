from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """
    Custom User model supporting RBAC (Role-Based Access Control).
    """
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('MANAGER', 'Manager'),
        ('USER', 'User'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='USER')

    def is_admin(self):
        return self.role == 'ADMIN'

    def is_manager(self):
        return self.role == 'MANAGER'
