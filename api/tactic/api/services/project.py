from rest_framework.pagination import PageNumberPagination
from api.models import Project
from api.serializers import ProjectSerializer
from api.utils import StatusError, StatusSuccess

class ProjectService:
    def create_new_project(data):
        try:
            project_data = data
            serialiser = ProjectSerializer(data=project_data)
            if serialiser.is_valid(raise_exception=True):
                data = ProjectSerializer(serialiser.save()).data
                response = {
                    "project": data,
                }
                response.update(StatusSuccess.PROJECT_CREATED_SUCCESSFULLY)
                return response
        except Exception as ex:
            print(ex)
            return StatusError.INVALID_NAME

    def update_project(id, data):
        try:
            project_id = id
            if project_id is not None:
                project = Project.objects.get(id=project_id, is_deleted=False)
                serialiser = ProjectSerializer(project, data=data, partial=True)
                if serialiser.is_valid(raise_exception=True):
                    serialiser.save()
                    return StatusSuccess.PROJECT_MODIFIED_SUCCESSFULLY
            else:
                raise Exception("Data not provided.")

        except Exception as ex:
            print(ex)
            return StatusError.INVALID_GENERAL

    def delete_project(id):
        try:
            project_id = id
            if project_id is not None:
                project = Project.objects.get(id=project_id, is_deleted=False)
                data = project
                data.is_deleted = True
                serialiser = ProjectSerializer(project, data=data)
                if serialiser.is_valid(raise_exception=True):
                    serialiser.save()
                    return StatusSuccess.PROJECT_DELETED_SUCCESSFULLY
            else:
                raise Exception("Data not provided.")

        except Exception as ex:
            print(ex)
            return StatusError.INVALID_GENERAL

    def get_project(id):
        try:
            project_id = id
            project = Project.objects.get(id=project_id, is_deleted=False)
            serialiser = ProjectSerializer(project)
            return serialiser.data

        except Exception as ex:
            raise Exception(StatusError.INVALID_GENERAL)

    def get_all_projects(request):
        try:
            projects = Project.objects.filter(is_deleted=False).order_by(
                "-time_modified"
            )
            paginator = PageNumberPagination()
            paginator.page_size = request.query_params.get("limit")
            paginated_projects = paginator.paginate_queryset(projects, request)
            serializer = ProjectSerializer(paginated_projects, many=True)
            return {
                "projects": serializer.data,
                "count": paginator.page.paginator.count,
                "next": paginator.get_next_link(),
                "previous": paginator.get_previous_link()
            }

        except Exception as ex:
            print(ex)
            return StatusError.INVALID_GENERAL