from rest_framework import serializers
from taskapp.models import Project, ProjectMember,TaskComment, ProjectTask


class ProjectMemberSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source="user.email", read_only=True)
    class Meta:
        model = ProjectMember
        fields =["id", "project", "user", "role"]
        read_only_fields = ["project"]


class TaskCommentSerializer(serializers.ModelSerializer):
    task = serializers.CharField(source="task.id", read_only=True)
    class Meta:
        model = TaskComment
        fields = ["id", "content", "task", "created_at", "user"]


class ProjectTaskSerializer(serializers.ModelSerializer):
    comment = TaskCommentSerializer(many=True, read_only=True)
    class Meta:
        model = ProjectTask
        fields = ["id", "project", "assigned_to", "title", "due_date", "created_at", "comment", "status"]


class ProjectSerializer(serializers.ModelSerializer):
    members = ProjectMemberSerializer(many=True, read_only=True)
    project_tasks = ProjectTaskSerializer(many=True, read_only=True)
    owner_email = serializers.CharField(source="owner.email", read_only=True)
    
    class Meta:
        model = Project
        fields = ["id", "owner_email", "name", "created_at", "members", "project_tasks"]

