from django.urls import path 
from . import views


urlpatterns = [
    # Member
    path("members/", views.MemberListCreateView.as_view(), name="member-list"),
    path("members/<int:pk>/", views.MemberDetailView.as_view(), name="member-detail"),
    # Team
    path("teams/", views.TeamListCreateView.as_view(), name="team-list"),
    path("teams/<int:pk>/", views.TeamDetailView.as_view(), name="team-detail"),
    path("teams/<int:team_id>/members/", views.TeamMembersView.as_view(), name="team-members"),
    path("teams/<int:team_id>/members/<int:member_id>/",views.TeamMemberDetailView.as_view(), name="team-member-detail",),

    # Project
    path("projects/", views.ProjectListCreateView.as_view(), name="project-list"),
    path("projects/<int:pk>/", views.ProjectDetailView.as_view(), name="project-detail"),

    # Task
    path("tasks/", views.TaskListCreateView.as_view(), name="task-list"),
    path("tasks/<int:pk>/", views.TaskDetailView.as_view(), name="task-detail"),
    path("tasks/<int:task_id>/comments/", views.TaskCommentView.as_view(), name="task_comments"),

    # Comments
    path("comments/<int:task_id>/", views.CommentDetailView.as_view(), name="comment-detail"),
]