from django.urls import path
from .views import AssignmentListView, AssignmentCreateView, AssignmentDeleteView, AssignmentUpdateView 
from .views import  AssignmentRetrieveView

urlpatterns = [
   path('list/', AssignmentListView.as_view(), name='assignment_list'),
   path('create/', AssignmentCreateView.as_view(), name='assignment-create'),
   path('<int:pk>/', AssignmentRetrieveView.as_view(), name='assignment-retrieve'),
   path('<int:pk>/update/', AssignmentUpdateView.as_view(), name='assignment_update'),
   path('<int:pk>/delete/', AssignmentDeleteView.as_view(), name='assignment_delete'),
]