from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Entry


@receiver(post_save, sender=Entry)
def log_entry_created(sender, instance, created, **kwargs):
    if created:
        print(f"Nouvelle note créée par {instance.author} : {instance.title}")
