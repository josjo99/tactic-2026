from .gap_analysis import GapAnalyser
from .exercise_generation import ExerciseGenerator
from .interactive_game import InteractiveGameMaster

get_gap_analysis_prompt = GapAnalyser.get_formatted_prompt
get_exercise_generation_prompt = ExerciseGenerator.get_formatted_prompt
get_interactive_exercise_prompt = InteractiveGameMaster.get_formatted_prompt

__all__ = [
    'get_gap_analysis_prompt',
    'get_exercise_generation_prompt'
    'get_interactive_exercise_prompt'
]