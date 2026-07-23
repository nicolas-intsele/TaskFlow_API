from django.db import models
from django.core.exceptions import ValidationError

class Member(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name
    

class Team(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    members = models.ManyToManyField(Member, related_name="teams", blank=True)

    def __str__(self):
        return self.name
    

class Project(models.Model):

    class Status(models.TextChoices):
        ACTIVE = "actif"
        ARCHIVED = "Archivé"

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default="")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)
    team = models.ForeignKey(Team, related_name="projects", on_delete=models.CASCADE)

    def __str__(self):
        return self.title
    

class Task(models.Model):

    class Status(models.Choices):
        TODO = "à faire"
        IN_PROGRESS = "En cours"
        DONE = "Terminé"
    
    class Priority(models.Choices):
        LOW = "basse"
        MEDIUM = "moyenne"
        HIGH = "Haute"

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default="")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.TODO)
    priority = models.CharField(max_length=20, choices=Priority.choices, default=Priority.MEDIUM)
    due_date = models.DateField(null=True, blank=True)
    project = models.ForeignKey(Project, related_name="tasks", on_delete=models.CASCADE)
    assignee = models.ForeignKey(Member, related_name="tasks", on_delete=models.SET_NULL, null=True, blank=True)

    def clean(self):
        # Règle métier
        if self.assignee_id and self.project_id:
            if not self.project.team.members.filter(pk=set.assignee_id).exists():
                raise ValidationError({"assignee": "Ce membre n'appartient pas à l'équipe du projet"})
            
    def __str__(self):
        return self.title
    

class Comment(models.Model):
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(Member, related_name="comments", on_delete=models.CASCADE)
    task = models.ForeignKey(Task, related_name="comments", on_delete=models.CASCADE)

    def __str__(self):
        return f"Commentaire par {self.author} sur {self.task}"