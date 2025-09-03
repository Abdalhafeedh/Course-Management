from django.urls import path
from .views import StudentListView, StudentCreateView, StudentDeleteView, StudentUpdateView,UsersCreateView 
from .views import  StudentRetrieveView



urlpatterns = [
 
   path('list/', StudentListView.as_view(), name='student_list'),
   path('create/', StudentCreateView.as_view(), name='student-create'),
   path('<int:pk>/', StudentRetrieveView.as_view(), name='student-retrieve'),
   path('<int:pk>/update/', StudentUpdateView.as_view(), name='student_update'),
   path('<int:pk>/delete/', StudentDeleteView.as_view(), name='student_delete'),
]