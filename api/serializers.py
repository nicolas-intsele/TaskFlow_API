from django.core.exceptions import ValidationError
from rest_framework import serializers

from .models import Comment, Member, Project, Task, Team


# Member
class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = ["id", "name", "email"]


# Team
class TeamReadSerializer(serializers.ModelSerializer):
    member = MemberSerializer(many=True, read_only=True)
    class Meta:
        model = Team
        fields = ["id", "name", "description", "created_at", "members", "member"]

class TeamWriteSerializer(serializers.ModelSerializer):
    member_ids = serializers.PrimaryKeyRelatedField(source="members", queryset=Member.objects.all(), many=True, required=False,)
    class Meta:
        model = Team
        fields = ["id", "name", "description", "member_ids"]

class TeamMemberActionSerializer(serializers.Serializer):
    member_id = serializers.PrimaryKeyRelatedField(source="member", queryset=Member.objects.all())


# Project
class ProjectReadSerializer(serializers.ModelSerializer):
    team =serializers.StringRelatedField()
    team_id = serializers.IntegerField(source="team.id", read_only=True)

    class Meta:
        model = Project
        fields = ["id", "title", "description", "status", "team", "team_id"]

class ProjectWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ["id", "title", "description", "status", "team"]


#Task
class TaskReadSerializer(serializers.ModelSerializer):
    project = serializers.StringRelatedField()
    project_id = serializers.IntegerField(source="project.id", read_only=True)
    assignee = MemberSerializer(read_only=True)

    class Meta:
        model = Task
        fields = ["id", "title", "description", "status", "priority", "due_date", "project", "project_id", "assignee",]


class TaskWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "description", "status", "priority", "due_date", "project", "assignee",]

    def validate(self, attrs):
        project = attrs.get("project", getattr(self.instance, "project", None))
        assignee = attrs.get("assignee", getattr(self.instance, "assignee", None))
        if assignee is not None and project is not None:
            if not project.team.members.filter(pk=assignee.pk).exists():
                raise serializers.ValidationError({"assignee": (f"Le membre '{assignee.name}' n'appartient pas à l'équipe '{project.team.name}' propriétaire du projet")})
        return attrs
    
    def validate_status(self, value):
        valid_values = [choice for choice, _ in Task.Status.choices]
        if value not in valid_values:
            raise serializers.ValidationError(f"Status invalide '{value}'. Valeurs autorisées: {valid_values}")
        return value
    
    def validate_priority(self, value):
        valid_values = [choice for choice, _ in Task.Priority.choices]
        if value not in valid_values:
            raise serializers.ValidationError(f"Priorité invalide '{value}'. Valeurs autorisées: {valid_values}")
        return value
    

# Comment
class CommentReadSerializer(serializers.ModelSerializer):
    author = MemberSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ["id", "content", "created_at", "author", "task"]


class CommentWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ["id", "content", "author", "task"]

    def validate(self, attrs):
        task = attrs.get("task", getattr(set.instance, "task", None))
        author = attrs.get("author", getattr(self.instance, "author", None))
        if task is not None and author is not None:
            if not task.project.team.members.filter(pk=author.pk).exists():
                raise serializers.ValidationError({"author": (f"L'auteur '{author.name}' n'appartient pas à propriétaire de la tâche commentée")})
        return attrs