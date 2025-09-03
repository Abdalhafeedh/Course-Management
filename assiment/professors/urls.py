from django.urls import path

from .views import ProfessorListView, ProfessorCreateView, ProfessorDeleteView, ProfessorUpdateView 
from .views import  ProfessorRetrieveView


urlpatterns = [

   path('list/', ProfessorListView.as_view(), name='professor_list'),
   path('create/', ProfessorCreateView.as_view(), name='professor-create'),
   path('<int:pk>/', ProfessorRetrieveView.as_view(), name= 'professor-retrieve'),
   path('<int:pk>/update/', ProfessorUpdateView.as_view(), name='professor_update'),
   path('<int:pk>/delete/', ProfessorDeleteView.as_view(), name='professor_delete'),
]