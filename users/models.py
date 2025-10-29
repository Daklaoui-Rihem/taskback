from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Your custom fields here
    phone = models.CharField(max_length=15, blank=True, null=True)
    role = models.CharField(max_length=50, blank=True, null=True)
    # ... other fields
    
    # ADD THESE TWO LINES to fix the clash:
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_user_set',  # Changed from 'user_set'
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_user_set',  # Changed from 'user_set'
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )
    
    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'