from django.urls import path

from . import views

urlpatterns = [
    path("practice/session/", views.PracticeSessionView.as_view()),
    path("practice/answer/", views.AnswerView.as_view()),
    path("materials/<str:slug>/plan/", views.PlanView.as_view()),
    path("schedule/", views.ScheduleView.as_view()),
    path("schedule/regenerate/", views.ScheduleRegenerateView.as_view()),
    path("schedule/hours/", views.StudyHoursView.as_view()),
    path("schedule/settings/", views.ScheduleSettingsView.as_view()),
    path("schedule/preview/", views.SchedulePreviewView.as_view()),
    path("schedule/swap/", views.SwapView.as_view()),
    path("schedule/sessions/<str:slug>/<str:key>/", views.SessionView.as_view()),
    path("stats/dashboard/", views.DashboardView.as_view()),
]
