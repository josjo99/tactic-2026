import json
from api.models import File, Project
from api.serializers import FileSerializer
from api.utils import StatusError, StatusSuccess
from django.core.files.base import ContentFile


class FileService:
    # TODO
    def add_file_to_project(data, files):
        try:
            background = files.get("background")
            irp = files.get("irp")
            systems = files.get("systems")
            bcdr = files.get("bcdr")
            all_files = [background, bcdr, irp, systems]
            all_file_records = []
            for index, file in enumerate(all_files):
                all_file_records.append(
                    {
                        "name": file.name,
                        "file": file,
                        "file_type": index,
                        "project_id": data.get("project_id"),
                    }
                )
            serializer = FileSerializer(data=all_file_records, many=True)
            if serializer.is_valid(raise_exception=True):
                data = FileSerializer(serializer.save()).data
                response = {"files": data}
                response.update(StatusSuccess.FILE_ADDED_SUCCESSFULLY)
                return response
        except Exception as ex:
            print(ex)
            return StatusError.INVALID_GENERAL

    def delete_file(project_id, file_id):
        try:
            if project_id is not None:
                file = File.objects.get(project_id=project_id, id=file_id)
                data = file
                data.is_deleted = True
                serializer = FileSerializer(file, data=data)
                if serializer.is_valid(raise_exception=True):
                    serializer.save()
                    return StatusSuccess.FILE_DELETED_SUCCESSFULLY
                else:
                    raise Exception("Data not provided.")
        except Exception as ex:
            print(ex)
            return StatusError.INVALID_GENERAL

    def get_files(project):
        try:
            project_id = project
            if project_id is not None:
                files = File.objects.filter(project_id=project_id, is_deleted=False)
                serializer = FileSerializer(files, many=True)
                return {"files": serializer.data, "count": len(serializer.data)}
            else:
                raise Exception("Data not provided.")

        except Exception as ex:
            print(ex)
            return StatusError.INVALID_GENERAL

    def get_file_contents(project, file):
        try:
            project_id = project
            file_id = file
            if project_id is not None:
                file_record = File.objects.get(project_id=project_id, id=file_id)
                content = file_record.file.read().decode("utf-8")
                return {"content": content}
            else:
                raise Exception("Data not provided.")

        except Exception as ex:
            print(ex)
            return StatusError.INVALID_GENERAL

    def update_file_contents(project, file, content):
        try:
            project_id = project
            file_id = file
            if project_id is not None:
                file_record = File.objects.get(project_id=project_id, id=file_id)
                content = content.encode("utf-8")
                file_record.file.save(
                    file_record.file.name, ContentFile(content), save=True
                )
                return StatusSuccess.FILE_MODIFIED_SUCCESSFULLY
            else:
                raise Exception("Data not provided.")

        except Exception as ex:
            print(ex)
            return StatusError.INVALID_GENERAL

    def create_after_action_report(project, data):
        try:
            project_id = project
            if project_id is not None:
                project_record = Project.objects.get(id=project_id)
                json_string = json.dumps(data, indent=2)
                file_object, created = File.objects.get_or_create(
                    project=project_record,
                    name=project_id + "_exercise_report.json",
                    file_type=7,
                )
                if not created and file_object.file:
                    file_object.file.delete(save=False)

                file_object.file.save(
                    f"{project_id}-exercise.json",
                    ContentFile(json_string.encode("utf-8")),
                    save=True,
                )
                return StatusSuccess.FILE_ADDED_SUCCESSFULLY
            else:
                raise Exception("Data not provided.")

        except Exception as ex:
            print(ex)
            return StatusError.INVALID_GENERAL
        
    def get_after_action_report(project_id):
        try:
            if project_id is not None:
                report_record = File.objects.get(project=project_id, name__contains="exercise_report.json")
                content = report_record.file.read().decode("utf-8")
                response = json.loads(content)
                return response
            else:
                raise Exception("Data not provided.")

        except Exception as ex:
            print(ex)
            return StatusError.INVALID_GENERAL
