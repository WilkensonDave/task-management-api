from django.contrib import admin
from taskapp.models import Project, ProjectMember, ProjectTask, TaskComment
# Register your models here.

admin.site.register(Project)
admin.site.register(ProjectMember)
admin.site.register(ProjectTask)
admin.site.register(TaskComment)