from rest_framework import serializers
from api.models import File, Project, Standard

class StandardSerializer(serializers.ModelSerializer):
    name = serializers.CharField(min_length=3, max_length=150, allow_blank=False)
    document = serializers.FileField(max_length=150, required=True)
    time_created = serializers.IntegerField(allow_null=True, required=False)
    time_modified = serializers.IntegerField(allow_null=True, required=False)
    id = serializers.UUIDField(read_only=True)
    is_deleted = serializers.BooleanField(allow_null=True, default=False, read_only=True)

    class Meta:
        model = Standard
        fields = ['id','name', 'time_created', 'time_modified', 'is_deleted', 'document']
        read_only = ['id', 'time_created', 'time_modified', 'is_deleted']

class ProjectSerializer(serializers.ModelSerializer):

    name = serializers.CharField(min_length=3, max_length=150, allow_blank=False)
    conversation_id = serializers.CharField(min_length=26, max_length=26, allow_blank=True, default="")
    standard_id = StandardSerializer(read_only=True)
    time_created = serializers.IntegerField(allow_null=True, required=False)
    time_modified = serializers.IntegerField(allow_null=True, required=False)
    id = serializers.UUIDField(read_only=True)
    is_deleted = serializers.BooleanField(allow_null=True, default=False, read_only=True)

    class Meta:
        model = Project
        fields = ['id','name', 'time_created', 'time_modified', 'conversation_id', 'is_deleted', 'standard_id']
        read_only = ['id', 'time_created', 'time_modified', 'is_deleted']


class FileSerializer(serializers.ModelSerializer):

    name = serializers.CharField(min_length=3, max_length=150, allow_blank=False)
    file = serializers.FileField(max_length=150, required=True)
    file_type = serializers.ChoiceField(choices=[(0, "Background"), (1, "BCDR"), (2, "IRP"), (3, "Systems"), (4, "Standard"), (5, 'Gap Analysis'), (6, 'Exercise'), (7, 'Other')], required=True)
    project_id = serializers.UUIDField(read_only=False)
    time_created = serializers.IntegerField(allow_null=True, required=False)
    time_modified = serializers.IntegerField(allow_null=True, required=False)
    id = serializers.UUIDField(read_only=True)
    is_deleted = serializers.BooleanField(allow_null=True, default=False, read_only=True)

    class Meta:
        model = File
        fields = ['id', 'name', 'time_created', 'time_modified', 'project_id', 'is_deleted', 'file', 'file_type']
        read_only_fields = ['id', 'time_created', 'time_modified', 'is_deleted']