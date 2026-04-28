from django.db import models

# Create your models here.
class Tag(models.Model):
    name = models.CharField(max_length=250)
    
    def __str__(self):
        return f"{self.name}"


class Task(models.Model):
    content = models.CharField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField(null=True, blank=True)
    status = models.BooleanField(default=False)
    tags = models.ManyToManyField(Tag, related_name="tasks")
