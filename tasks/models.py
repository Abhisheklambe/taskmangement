from django.db import models

# Create your models here.
from django.db import models
from accounts.models import User

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    assigned_to = models.ForeignKey(User, on_delete=models.CASCADE) # assigned to colum madhe foregin key use krun apan  user shi  Account madhala user table shi conect hoto
    created_by = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='created_tasks'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
       return self.title

