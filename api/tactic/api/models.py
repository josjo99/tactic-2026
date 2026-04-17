from django.db import models
from django.core.files.storage import FileSystemStorage
import uuid

# Create your models here.
class SecureModel(models.Model):
    id = models.UUIDField(primary_key=True, unique=True, editable=False, default=uuid.uuid4, auto_created=True, blank=False, null=False)
    name = models.CharField("Name", max_length=150, blank=False)
    time_created = models.BigIntegerField("Created", blank=False, null=False)
    time_modified = models.BigIntegerField("Last Modified", blank=False, null=False)
    is_deleted = models.BooleanField("Is Deleted", default=False, blank=False, null=False)

    class Meta:
        abstract = True

class Standard(SecureModel):
    document = models.FileField("Document", max_length=250, upload_to="standards", default="")

class Project(SecureModel):
    conversation_id = models.CharField("Jules Conversation Id", blank=True, max_length=26)
    standard_id = models.ForeignKey(Standard, to_field='id', on_delete=models.PROTECT, related_name='standard_id', default='7d3c67ee-844c-4b6c-927c-daef03a776b3')

class File(SecureModel):
    project = models.ForeignKey(Project, to_field='id', on_delete=models.PROTECT, related_name="file")
    file = models.FileField("File", max_length=250, upload_to="files", default="", )
    file_type = models.IntegerField(choices=[(0, "Background"), (1, "BCDR"), (2, "IRP"), (3, "Systems"), (4, "Standard"), (5, 'Gap Analysis'), (6, 'Exercise'), (7, 'Exercise Report'), (8, 'Other')], default=8)
