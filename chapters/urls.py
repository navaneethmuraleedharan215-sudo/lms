
from django.urls import path,include
from chapters.views import LessonCreateView,LessonRetrieveUpdateDeleteView

urlpatterns=[
    path("<int:pk>/lessons/",LessonCreateView.as_view()),
    path("lessons/<int:pk>/",LessonRetrieveUpdateDeleteView.as_view()),
]