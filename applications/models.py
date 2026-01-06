#from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from jobs.models import Job






class Application(models.Model):
    STATUS = [
        ('applied','Applied'),
        ('interview','Interview'),
        ('rejected','Rejected'),
        ('hired','Hired')
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS, default='applied')
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user','job')
