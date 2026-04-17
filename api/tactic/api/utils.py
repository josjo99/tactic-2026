from django.utils import timezone
from typing import Dict, Any, Optional
import logging
import requests
import re

# Timezone-aware start of day


def get_current_date_bounds_in_milliseconds():
    start_of_day = timezone.now().replace(hour=0, minute=0, second=0)
    end_of_day = timezone.now().replace(hour=23, minute=59, second=59)
    milliseconds_start_of_day = int(start_of_day.timestamp() * 1000)
    milliseconds_end_of_day = int(end_of_day.timestamp() * 1000)
    return (milliseconds_start_of_day, milliseconds_end_of_day)


def get_current_time_in_milliseconds():
    current_time = timezone.now()
    milliseconds = int(current_time.timestamp() * 1000)
    return milliseconds


def extract_markdown(content):
    match = re.search(r"<markdown>(.*?)</markdown>", content, re.DOTALL)
    return match.group(1).strip() if match else None


def extract_exercise_response_json(content):
    match = re.search(r"<json>(.*?)</json>", content, re.DOTALL)
    json_str = match.group(1).strip() if match else None
    json_str = json_str.replace('\\', '\\\\')
    return json_str

def extract_json(content):
    match = re.search(r"<json>(.*?)</json>", content, re.DOTALL)
    json_str = match.group(1).strip() if match else None
    return json_str

class StatusSuccess:
    PROJECT_CREATED_SUCCESSFULLY = {
        "code": 201,
        "msg": "Project was created successfully.",
    }
    PROJECT_MODIFIED_SUCCESSFULLY = {
        "code": 202,
        "msg": "Project was updated successfully.",
    }
    PROJECT_DELETED_SUCCESSFULLY = {
        "code": 203,
        "msg": "Project was deleted successfully.",
    }
    FILE_ADDED_SUCCESSFULLY = {"code": 204, "msg": "File was added successfully."}
    FILE_DELETED_SUCCESSFULLY = {"code": 205, "msg": "File was deleted successfully."}
    FILE_MODIFIED_SUCCESSFULLY = {"code": 206, "msg": "File was updated successfully."}
    GAPS_ANALYSIS_TASK_CREATED_SUCCESSFULLY = {
        "code": 207,
        "msg": "Gap Analysis Task Created.",
    }
    GAPS_ANALYSIS_TASK_PROCESSING = {
        "code": 208,
        "msg": "Gap Analysis Task is being Processed.",
    }
    GAPS_ANALYSIS_TASK_COMPLETED_SUCCESSFULLY = {
        "code": 209,
        "msg": "Gap Analysis Task Complete And Report Created.",
    }
    EXERCISE_GENERATION_TASK_CREATED_SUCCESSFULLY = {
        "code": 210,
        "msg": "Exercise Generation Task Created.",
    }
    EXERCISE_GENERATION_TASK_PROCESSING = {
        "code": 211,
        "msg": "Exercise Generation Task is being Processed.",
    }
    EXERCISE_GENERATION_TASK_COMPLETED_SUCCESSFULLY = {
        "code": 212,
        "msg": "Exercise Generation Task Complete And Report Created.",
    }
    INTERACTIVE_EXERCISE_GENERATION_TASK_CREATED_SUCCESSFULLY = {
        "code": 213,
        "msg": "Interactive Exercise Task Created.",
    }
    INTERACTIVE_EXERCISE_GENERATION_TASK_PROCESSING = {
        "code": 214,
        "msg": "Interactive Exercise Task is being Processed.",
    }
    INTERACTIVE_EXERCISE_GENERATION_TASK_COMPLETED_SUCCESSFULLY = {
        "code": 215,
        "msg": "Interactive Exercise Task Complete.",
    }

class StatusError:
    INVALID_NAME = {"code": 401, "msg": "Please provide a valid name."}
    INVALID_CONVERSATION = {
        "code": 402,
        "msg": "Please provide a valid conversation id.",
    }
    INVALID_GENERAL = {"code": 403, "msg": ""}
    GAPS_ANALYSIS_TASK_FAILED = {"code": 208, "msg": "Gap Analysis Task Failed."}


file_types = {"background": 0, "bc_dr": 1, "irp": 2, "systems": 3, "other": 4}
