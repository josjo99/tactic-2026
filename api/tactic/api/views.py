from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status
import json
from api.services import ProjectService, FileService, JulesService
from api.utils import StatusError


class ProjectView(APIView):
    response_status = None
    response = None

    def get(self, request):
        try:
            id = request.query_params.get("id")
            if id:
                response = ProjectService.get_project(id)
                return Response(data=response, status=status.HTTP_200_OK)
            response = ProjectService.get_all_projects(request)
            return Response(data=response, status=status.HTTP_200_OK)
        except Exception as ex:
            response = StatusError.INVALID_GENERAL.update({"result": []})
            return Response(data=response, status=status.HTTP_400_BAD_REQUEST)
        

    def post(self, request):
        data = request.data
        response = ProjectService.create_new_project(data)
        return Response(data=response, status=status.HTTP_200_OK)

    def put(self, request):
        data = request.data
        id = request.query_params["id"]
        response = ProjectService.update_project(id, data)
        return Response(data=response, status=status.HTTP_200_OK)

    def delete(self, request):
        id = request.query_params["id"]
        response = ProjectService.delete_project_project(id)
        return Response(data=response, status=status.HTTP_200_OK)


class FileView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request):
        file = request.query_params.get("file")
        project = request.query_params.get("project")
        if project is not None:
            if file is not None:
                response = FileService.get_file_contents(project=project, file=file)
            else:
                response = FileService.get_files(project=project)
        else:
            response = StatusError.INVALID_GENERAL
        return Response(data=response, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data
        files = request.FILES
        if data.get("project_id") is not None:
            response = FileService.add_file_to_project(data, files)
        else:
            response = StatusError.INVALID_GENERAL
        return Response(data=response, status=status.HTTP_200_OK)

    def delete(self, request):
        project_id = request.query_params.get("project")
        file_id = request.query_params.get("file")
        if project_id is not None and file_id is not None:
            response = FileService.delete_file(project_id, file_id)
        else:
            response = StatusError.INVALID_GENERAL
        return Response(data=response, status=status.HTTP_200_OK)

    def put(self, request):
        project_id = request.query_params.get("project")
        file_id = request.query_params.get("file")
        content = request.data.get("content")
        if project_id is not None and file_id is not None:
            response = FileService.update_file_contents(project_id, file_id, content)
        else:
            response = StatusError.INVALID_GENERAL
        return Response(data=response, status=status.HTTP_200_OK)


class GapAnalysisView(APIView):
    def post(self, request):
        project_id = request.data["project_id"]
        response = JulesService.analyse_gaps(project_id)
        return Response(data=response, status=status.HTTP_200_OK)


class ExerciseView(APIView):
    def post(self, request):
        project_id = request.data["project_id"]
        response = JulesService.generate_exercise(project_id)
        return Response(data=response, status=status.HTTP_200_OK)

    def delete(self, request):
        pass


class InteractiveExerciseView(APIView):
    def post(self, request):
        data = request.data
        response = JulesService.handle_interactive_exercise(
            data["project_id"],
            data["game_state"],
            data["recent_decisions"],
            data["message_history"],
            data["message"],
        )
        return Response(data=response, status=status.HTTP_200_OK)

class ExerciseReportView(APIView):
    def post(self, request):
        data = request.data
        project_id = data["project"]
        del data["project"]
        response = FileService.create_after_action_report(project_id, data)
        return Response(data=data, status=status.HTTP_200_OK)

    def get(self, request):
        project_id = request.query_params.get("id")
        response = FileService.get_after_action_report(project_id)
        return Response(data=response, status=status.HTTP_200_OK)