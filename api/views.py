from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend

from .filters import TaskFilter
from .models import Comment, Member, Project, Task, Team
from .serializers import (
    MemberSerializer,
    TeamReadSerializer,
    TeamWriteSerializer,
    TeamMemberActionSerializer,
    ProjectReadSerializer,
    ProjectWriteSerializer,
    TaskReadSerializer,
    TaskWriteSerializer,
    CommentReadSerializer,
    CommentWriteSerializer,
)



# Member
class MemberListCreateView(generics.ListCreateAPIView):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer

class MemberDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer



# Team
class TeamListCreateView(generics.ListCreateAPIView):
    queryset = Team.objects.all().prefetch_related("members")

    def get_serializer_class(self):
        return TeamWriteSerializer if self.request.method == "POST" else TeamReadSerializer
    
    def create(self, request, *args, **kwargs):
        write_serializer = TeamWriteSerializer(data=request.data)
        write_serializer.is_valid(raise_exception=True)
        team = write_serializer.save()
        return Response(TeamReadSerializer(team).data, status=status.HTTP_201_CREATED)
    

class TeamDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Team.objects.all().prefetch_related("members")

    def get_serializer_class(self):
        return TeamReadSerializer if self.request.method == "GET" else TeamWriteSerializer
    
    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        partial = kwargs.pop("partial", False)
        write_serializer = TeamWriteSerializer(instance, data=request.data, partial=partial)
        write_serializer.is_valid(raise_exception=True)
        team = write_serializer.save()
        return Response(TeamReadSerializer(team).data)
    

class TeamMembersView(APIView):
    def delete(self, request, team_id, member_id):
        team = get_object_or_404(Team, pk=team_id)
        serializer = TeamMemberActionSerializer(data=request.data)
        member = serializer.validated_data["member"]
        team.members.add(member)
        return Response(TeamReadSerializer(team).data, status=status.HTTP_200_OK)
    

class TeamMemberDetailView(APIView):
    def delete(self, request, team_id, member_id):
        team = get_object_or_404(Team, pk=team_id)
        member = get_object_or_404(Member, pk=member_id)
        if not team.members.filter(pk=member.pk).exist():
            return Response({"detail": "Ce membre ne fait pas partie de cette équipe"}, status=status.HTTP_400_BAD_REQUEST,)
        team.members.remove(member)
        return Response(status=status.HTTP_204_NO_CONTENT)



# Project
class ProjectListCreateView(generics.ListCreateAPIView):
    queryset = Project.objects.select_related("team").all()

    def get_serializer_class(self):
        return ProjectWriteSerializer if self.request.method == "POST" else ProjectReadSerializer
    
    def create(self, request, *args, **kwargs):
        write_serializer = ProjectWriteSerializer(data=request.data)
        write_serializer.is_valid(raise_exception=True)
        project = write_serializer.save()
        return Response(ProjectReadSerializer(project).data, status=status.HTTP_201_CREATED)
    

class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.objects.select_related("team").all()

    def get_serializer_class(self):
        return ProjectReadSerializer if self.request.method == "GET" else ProjectWriteSerializer
    
    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        partial = kwargs.pop("partial", False)
        write_serializer = ProjectWriteSerializer(instance, data=request.data, partial=partial)
        write_serializer.is_valid(raise_exception=True)
        project = write_serializer.save()
        return Response(ProjectReadSerializer(project).data)
    


# Task
class TaskListCreateView(generics.ListCreateAPIView):
    queryset = Task.objects.select_related("project", "project__team", "assignee").all()
    filter_backends = [DjangoFilterBackend]
    filterset_class = TaskFilter

    def get_serializer_class(self):
        return TaskWriteSerializer if self.request.method == "POST" else TaskReadSerializer
    
    def create(self, request, *args, **kwargs):
        write_serializer = TaskWriteSerializer(data=request.data)
        write_serializer.is_valid(raise_exception=True)
        task = write_serializer.save()
        return Response(TaskReadSerializer(task).data, status=status.HTTP_201_CREATED)
    

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.select_related("project", "project__team", "assignee").all()

    def get_serializer_class(self):
        return TaskReadSerializer if self.request.method == "GET" else TaskWriteSerializer
    
    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        partial = kwargs.pop("partial", False)
        write_serializer = TaskWriteSerializer(instance, data=request.data, partial=partial)
        write_serializer.is_valid(raise_exception=True)
        task = write_serializer.sae()
        return Response(TaskReadSerializer(task).data)



# Comment
class TaskCommentView(APIView):
    def get(self, request, task_id):
        get_object_or_404(Task, pk=task_id)
        comments = Comment.objects.filter(task_id=task_id).select_related("author")
        return Response(CommentReadSerializer(comments, many=True).data)
    
    def post(self, request, task_id):
        task = get_object_or_404(Task, pk=task_id)
        data = request.data.copy()
        data["task"] = task.id
        serializer = CommentWriteSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        comment = serializer.save()
        return Response(CommentReadSerializer(comment).data, status=status.HTTP_201_CREATED)
    

class CommentDetailView(generics.DestroyAPIView):
    queryset = Comment.objects.all()
