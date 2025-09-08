# users/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import UserProfile


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """
    Ensure every User has a related UserProfile.
    """
    if created:
        # Create profile for new user
        UserProfile.objects.create(
            user=instance,
            name=instance.username,
            email=instance.email
        )
    else:
        # Ensure profile exists (get_or_create)
        UserProfile.objects.get_or_create(
            user=instance,
            defaults={"name": instance.username, "email": instance.email}
        )
