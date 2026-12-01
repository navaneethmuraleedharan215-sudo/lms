from django.urls import path,include
from courses.views import CourseListcreateView,CourseRetrieveUpdateDeleteView

urlpatterns = [
    
    path('all/',CourseListcreateView.as_view()),
    path('details/<int:pk>/',CourseRetrieveUpdateDeleteView.as_view()),
    
]