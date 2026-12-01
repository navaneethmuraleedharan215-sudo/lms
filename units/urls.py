from django.urls import path,include
from units.views import ModuleCreateView

urlpatterns = [
    
    path("course/<int:pk>/modules/",ModuleCreateView.as_view()),
    
]