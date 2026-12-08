from django.urls import path,include
from units.views import ModuleCreateView,ModuleRetreiveUpdateDeleteView

urlpatterns = [
    
    path("course/<int:pk>/modules/",ModuleCreateView.as_view()),
    path("modules/<int:pk>/",ModuleRetreiveUpdateDeleteView.as_view()),
    
] 