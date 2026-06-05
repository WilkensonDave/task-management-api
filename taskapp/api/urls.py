from django.urls import path
from taskapp.api.views import home
from taskapp.api import views
urlpatterns = [
    path("", home, name="home"),
    path("project/<str:pk>/", views.ProjectView.as_view(), name="project"),
    path("createproject/", views.CreateProject.as_view(), name="createproject"),
    path("projects/", views.ProjectList.as_view(), name="projects"),
    path("project/<str:pk>/members/", views.ListProjectMember.as_view(), name="project-members"),
    path("project/<str:pk>/createmember/", views.CreateProjectMember.as_view(), name="createproject-member"),
    path("project/project-member/<str:pk>/", views.ProjectMemberView.as_view(), name="project-member"),
    path("project/<str:pk>/tasks/", views.ListTask.as_view(), name="project-tasks"),
    path("project/<str:pk>/task/create/", views.CreateTask.as_view(), name="create-project-task"),
    path("project/task/<str:pk>/", views.TaskView.as_view(), name="project-task"),
    path("task/<str:pk>/comments/", views.TaskCommentList.as_view(), name="task-comments"),
    path("task/<str:pk>/comment/create/", views.CreateTaskComment.as_view(), name="create-task-comment"),
    path("task/user/<str:pk>/comments/", views.TaskUserComment.as_view(), name="task-user-comments"),
    path("task/comment/user/", views.TaskUserComment.as_view(), name="user-comment"),
    path("task/comment/<str:pk>/", views.TaskCommentView.as_view(), name="task-comment"),
    
]
