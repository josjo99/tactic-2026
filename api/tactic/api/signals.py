from django.db.models.signals import pre_save
from django.dispatch import receiver
from api.models import Project, File
from api.utils import get_current_time_in_milliseconds


@receiver(pre_save, sender=File)
@receiver(pre_save, sender=Project)
def update_access_time(sender, instance, **kwargs):
    current_time = get_current_time_in_milliseconds()
    if instance._state.adding:
        instance.time_created = current_time
    instance.time_modified = current_time