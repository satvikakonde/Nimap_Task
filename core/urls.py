from django.urls import path
from . import views

urlpatterns = [
    path('clients/', views.ClientListCreateView.as_view()),
    path('clients/<int:pk>/', views.ClientDetailView.as_view()),
    path('clients/<int:client_id>/projects/', views.ProjectCreateView.as_view()),
    path('projects/', views.UserProjectsView.as_view()),
    path('users/', views.UserListView.as_view(), name='user-list')
]
