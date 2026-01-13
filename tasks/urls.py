from django.urls import path
from .views import AssignTaskView, MyTaskView

urlpatterns = [
    path('assign-task/', AssignTaskView.as_view()),
    path('my-tasks/', MyTaskView.as_view()),
    path("my-tasks/<int:id>/",MyTaskView.as_view())
]

