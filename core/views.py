from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Client, Project
from .serializers import *
from django.shortcuts import get_object_or_404

class ClientListCreateView(generics.ListCreateAPIView):
    queryset = Client.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        return ClientSerializer if self.request.method == 'GET' else ClientSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class ClientDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Client.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        return ClientDetailSerializer if self.request.method == 'GET' else ClientSerializer

class ProjectCreateView(generics.CreateAPIView):
    serializer_class = ProjectCreateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        client = get_object_or_404(Client, id=self.kwargs['client_id'])
        project = serializer.save(client=client, created_by=self.request.user)
        project.users.set(serializer.validated_data['users'])

class UserProjectsView(generics.ListAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.projects.all()

class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]