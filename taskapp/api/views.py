from django.http import HttpResponse
from rest_framework.exceptions import ValidationError
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAdminUser, IsAuthenticated, IsAuthenticatedOrReadOnly
from taskapp.api.serializers import ProjectMemberSerializer, TaskCommentSerializer, ProjectSerializer, ProjectTaskSerializer
from taskapp.models import Project, TaskComment, ProjectMember, ProjectTask
from rest_framework import generics
from taskapp.api.permissions import AdminOrReadOnly, TaskCommentsOwnerOrReadOnly, AddProjectMemberOrReadly, ProjectOwnerOrReadOnly,TaskCommentOrReadOnly
from taskapp.api.throttling import CreateCommentThrottle, projectListThrottle, taskProjectThrottle
from rest_framework.throttling import UserRateThrottle, AnonRateThrottle, ScopedRateThrottle
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from taskapp.api.pagination import ProjectPagination


def home(request):
    return HttpResponse("Hi there.")

class ProjectView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [AdminOrReadOnly]
    
    
class ProjectList(generics.ListAPIView):
    queryset = Project.objects.all().order_by("created_at")
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    throttle_classes = [ScopedRateThrottle]
    pagination_class = ProjectPagination
    throttle_scope = "project"
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["owner__email", "name", "created_at"]
    search_fields = ["owner__email", "name"]
    ordering_fields = ['created_at']
    

class CreateProject(generics.CreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAdminUser]
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class ListProjectMember(generics.ListAPIView):
    serializer_class = ProjectMemberSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["project__name", "user__email", "role"]
    
    def get_queryset(self):
        pk = self.kwargs.get("pk")
        return ProjectMember.objects.filter(project=pk)

class CreateProjectMember(generics.CreateAPIView):
    serializer_class = ProjectMemberSerializer
    permission_classes = [AddProjectMemberOrReadly]
    
    def get_queryset(self):
        return ProjectMember.objects.all()
    
    def perform_create(self, serializer):
        pk = self.kwargs.get('pk')
        project = get_object_or_404(Project, id=pk)
        serializer.save(project=project)


class ProjectMemberView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProjectMemberSerializer
    permission_classes = [AddProjectMemberOrReadly]
    queryset = ProjectMember.objects.all()

class ListTask(generics.ListAPIView):
    serializer_class = ProjectTaskSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["title", "project__name", "assigned_to", "status", "due_date"]
    search_fields = ["title", "^project__name", "=assigned_to__user__email", "^status", "=due_date"]
    ordering_fields = ['due_date', 'status']
    
    def get_queryset(self):
        pk = self.kwargs.get("pk")
        return ProjectTask.objects.filter(project=pk)

class CreateTask(generics.CreateAPIView):
    serializer_class = ProjectTaskSerializer
    permission_classes = [ProjectOwnerOrReadOnly]
    
    def perform_create(self, serializer):
        pk = self.kwargs.get("pk")
        project = get_object_or_404(Project, id=pk)
        serializer.save(project=project)

class TaskView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProjectTaskSerializer
    permission_classes = [ProjectOwnerOrReadOnly]
    queryset = ProjectTask.objects.all()


class TaskCommentList(generics.ListAPIView):
    serializer_class = TaskCommentSerializer
    permission_classes = [IsAuthenticated]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "task"
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["task__title", "user__email", "created_at"]
    
    def get_queryset(self):
        pk = self.kwargs.get("pk")
        return TaskComment.objects.filter(task=pk)


class CreateTaskComment(generics.CreateAPIView):
    serializer_class = TaskCommentSerializer
    permission_classes = [TaskCommentOrReadOnly]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "create-comment"
    
    def perform_create(self, serializer):
        pk = self.kwargs.get("pk")
        task = get_object_or_404(ProjectTask, id=pk)
        serializer.save(task=task)


class TaskCommentView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskCommentSerializer
    permission_classes = [TaskCommentsOwnerOrReadOnly]
    queryset = TaskComment.objects.all()
        

class TaskUserComment(generics.ListAPIView):
    serializer_class = TaskCommentSerializer
    
    def get_queryset(self):
        queryset=TaskComment.objects.all()
        user_id = self.request.query_params.get("user_id", None)
        
        if user_id is not None:
            queryset = queryset.filter(user__id=user_id)
        
        return queryset