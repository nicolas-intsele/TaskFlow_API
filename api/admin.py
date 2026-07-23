from django.contrib import admin

from .models import Member, Team, Project, Task, Comment

admin.site.register(Member)
admin.site.register(Team)
admin.site.register(Project)
admin.site.register(Task)
admin.site.register(Comment)