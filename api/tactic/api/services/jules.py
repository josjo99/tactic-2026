import threading
from uuid import uuid4
import logging
from django.core.cache import cache
from api.models import File, Project, Standard
from api.services.project import ProjectService
from api.services.thirdparty import jules_handler
from api.services.thirdparty.tasks import (
    perform_exercise_generation_task,
    perform_gap_analysis_task,
    handle_interactive_exercise_task
)
from api.utils import (
    StatusError,
    StatusSuccess,
    extract_markdown,
    get_current_time_in_milliseconds,
)
from django.core.files.base import ContentFile
import json


class JulesService:
    chat_handler = jules_handler

    def get_chat_history():
        pass

    def send_chat_message(message):
        response = jules_handler.invoke_model(message)
        return response.json()

    def analyse_gaps(project_id):
        try:
            if project_id is not None:
                response = perform_gap_analysis_task(project_id)
                response = {"response": response }
                response.update(
                    StatusSuccess.GAPS_ANALYSIS_TASK_CREATED_SUCCESSFULLY
                )
        except Exception as e:
            response = StatusError.INVALID_GENERAL
        return response

    def generate_exercise(project_id):
        try:
            if project_id is not None:
                response = perform_exercise_generation_task(project_id)
                response = {"response": response }
                response.update(
                    StatusSuccess.EXERCISE_GENERATION_TASK_COMPLETED_SUCCESSFULLY
                )
        except Exception as e:
            print(e)
            response = StatusError.INVALID_GENERAL
        return response

    def handle_interactive_exercise(project_id, game_state, recent_decisions, message_history, message):
        response_text = handle_interactive_exercise_task(project_id, game_state, recent_decisions, message_history, message)
        response = {"response": json.loads(response_text)}
        response.update(
            StatusSuccess.INTERACTIVE_EXERCISE_GENERATION_TASK_CREATED_SUCCESSFULLY
        )
        return response

    # def get_interactive_exercise_responses(task_id):
    #     exercise_prompts = cache.get(task_id)
    #     response = exercise_prompts
    #     response.update(StatusSuccess.INTERACTIVE_EXERCISE_GENERATION_TASK_COMPLETED_SUCCESSFULLY)