from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from api.views import ProjectView, FileView, GapAnalysisView, ExerciseView, InteractiveExerciseView, ExerciseReportView

url_patterns = [
    path("projects/", ProjectView.as_view()),
    path("files/", FileView.as_view()),
    path('gap-analysis/', GapAnalysisView.as_view()),
    path("exercise/", ExerciseView.as_view()),
    path("exercise/interactive/", InteractiveExerciseView.as_view()),
    path("exercise/report/", ExerciseReportView.as_view())
]

urlpatterns = format_suffix_patterns(url_patterns)