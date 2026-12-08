
from django.urls import path,include
from admissions.views import EnrollmentListView,EnrollmentCreateView,EnrollmentRetrieveUpdateDeleteView



urlpatterns=[
    path("enrollment/all/",EnrollmentListView.as_view()),
    path("<int:pk>/enrollment/",EnrollmentCreateView.as_view()),
    path("enrollment/<int:pk>/",EnrollmentRetrieveUpdateDeleteView.as_view()),

]
