# tasks.py (or in views.py)
from django.core.files.base import ContentFile
from django.core.cache import cache
import logging

from api.utils import (
    StatusError,
    StatusSuccess,
    extract_json,
    extract_exercise_response_json,
    extract_markdown,
    get_current_time_in_milliseconds,
)
from api.services.thirdparty import (
    jules_handler,
    get_gap_analysis_prompt,
    get_exercise_generation_prompt,
    get_interactive_exercise_prompt,
)
from api.models import File, Project, Standard
from api.services.project import ProjectService

logger = logging.getLogger(__name__)


def perform_gap_analysis_task(
    project_id,
):
    try:
        files = (
            File.objects.filter(project_id=project_id)
            .exclude(file_type__in=[5, 6, 7])
            .order_by("file_type")
        )
        project = Project.objects.get(id=project_id)
        project_standard = project.standard_id
        standard_file = Standard.objects.get(name=project_standard.name).document
        file_content = []
        for file in files:
            with open(file.file.path, "r") as opened_file:
                opened_file_content = ""
                for line in opened_file:
                    opened_file_content += line
                file_content.append(opened_file_content)
        with open(standard_file.path, "r") as opened_file:
            opened_file_content = ""
            for line in opened_file:
                opened_file_content += line
            file_content.append(opened_file_content)
        (
            background_content,
            bcdr_policy_content,
            ir_policy_content,
            systems_overview_content,
            standard_content,
        ) = file_content
        response = jules_handler.invoke_model(
            get_gap_analysis_prompt(
                standard=standard_content,
                background=background_content,
                ir_policy=ir_policy_content,
                bcdr_policy=bcdr_policy_content,
                systems_overview=systems_overview_content,
            )
        )
        if (
            response["results"][0]["conversationId"] != ""
            and project.conversation_id == ""
        ):
            ProjectService.update_project(
                project_id,
                {"conversation_id": response["results"][0]["conversationId"]},
            )
        response_text = extract_markdown(response["results"][0]["message"])
        file_object, created = File.objects.get_or_create(
            project_id=project_id,
            name=project_id + "-gap-analysis.md",
            file_type=5,
            is_deleted=False,
        )
        if not created and file_object.file:
            file_object.file.delete(save=False)

        file_object.file.save(
            f"{project_id}-gap-analysis.md",
            ContentFile(response_text.encode("utf-8")),
            save=True,
        )
        return {"status": "success", "at": get_current_time_in_milliseconds()}

    except Exception as e:
        return {
            "status": "failure",
            "at": get_current_time_in_milliseconds(),
            "description": str(e),
        }


def perform_exercise_generation_task(
    project_id,
):
    try:
        files = (
            File.objects.filter(project_id=project_id, is_deleted=False)
            .exclude(file_type__in=[6,7])
            .order_by("file_type")
        )
        file_content = []
        for file in files:
            with open(file.file.path, "r") as opened_file:
                opened_file_content = ""
                for line in opened_file:
                    opened_file_content += line
                file_content.append(opened_file_content)
        (
            background_content,
            bcdr_policy_content,
            ir_policy_content,
            systems_overview_content,
            gap_analysis_content,
        ) = file_content

        response = jules_handler.invoke_model(
            get_exercise_generation_prompt(
                background=background_content,
                ir_policy=ir_policy_content,
                bcdr_policy=bcdr_policy_content,
                systems_overview=systems_overview_content,
                gap_analysis=gap_analysis_content,
            )
        )
        response_text = extract_json(response["results"][0]["message"])
        file_object, created = File.objects.get_or_create(
            project_id=project_id,
            name=project_id + "-exercise.json",
            file_type=6,
        )
        if not created and file_object.file:
            file_object.file.delete(save=False)

        file_object.file.save(
            f"{project_id}-exercise.json",
            ContentFile(response_text.encode("utf-8")),
            save=True,
        )
        return {
            "status": "success",
            "at": get_current_time_in_milliseconds(),
        }
    except Exception as e:
        return (
            {
                "status": "failure",
                "at": get_current_time_in_milliseconds(),
                "description": str(e),
            },
        )


def handle_interactive_exercise_task(
    project_id, game_state, recent_decisions, message_history, message
):
    files = File.objects.filter(project_id=project_id, is_deleted=False).exclude(file_type__in=[7]).order_by(
        "file_type"
    )
    file_content = []
    for file in files:
        with open(file.file.path, "r") as opened_file:
            opened_file_content = ""
            for line in opened_file:
                opened_file_content += line
            file_content.append(opened_file_content)
    (
        background_content,
        bcdr_policy_content,
        ir_policy_content,
        systems_overview_content,
        gap_analysis_content,
        exercise_content,
    ) = file_content
    response = jules_handler.invoke_model(
        get_interactive_exercise_prompt(
            background=background_content,
            ir_plan=ir_policy_content,
            bcdr_plan=bcdr_policy_content,
            systems_overview=systems_overview_content,
            gap_analysis=gap_analysis_content,
            baseline_exercise=exercise_content,
            current_game_state=game_state,
            recent_decisions=recent_decisions,
            conversation_history=message_history,
            player_message=message,
        )
    )
    response_text = extract_exercise_response_json(response["results"][0]["message"])
    return response_text
