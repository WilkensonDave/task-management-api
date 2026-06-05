from django.db import models
from users.models import User
import uuid
# Create your models here.

USER_ROLES = (
    ("member", "Member"),
    ("guest", "Guest")
)

TASK_STATUS = (
    ("done", "Done"),
    ("in_progress", "In Progress"),
    ("todo", "To Do")
)

class Project(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4, unique=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="projects")
    name = models.CharField(blank=True, null=True, default="project_name", max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering=["created_at"]


class ProjectMember(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4, unique=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="members")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, related_name="project_member", null=True, blank=True)
    role = models.CharField(max_length=100, choices=USER_ROLES)
    
    def __str__(self):
        return f"Member {self.user.username} for project {self.project.name}"
    
    class Meta:
        unique_together = ["project", "user"]

class ProjectTask(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4, unique=True)
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, related_name="project_tasks", null=True, blank=True)
    title = models.CharField(max_length=200, null=True, blank=True)
    assigned_to = models.ForeignKey(ProjectMember, on_delete=models.CASCADE, related_name="tasks")
    status = models.CharField(max_length=30, choices=TASK_STATUS, default="todo")
    due_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"task {self.title}"

class TaskComment(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4, unique=True)
    task = models.ForeignKey(ProjectTask, on_delete=models.CASCADE, related_name="comments")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    content = models.CharField(max_length=300, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} commented on {self.task.title}"