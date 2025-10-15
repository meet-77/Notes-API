from django.db import models

# Create your models here.

class Note_details(models.Model):
    Note_title = models.CharField(max_length=50)
    Note_description = models.TextField()
    
    def __str__(self):
        return self.Note_title
    
    
    
    