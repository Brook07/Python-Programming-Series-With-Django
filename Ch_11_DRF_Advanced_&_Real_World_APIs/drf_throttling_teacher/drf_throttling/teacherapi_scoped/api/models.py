from django.db import models

# Teacher model to store teacher information in the database
class Teacher(models.Model):
    name = models.CharField(max_length=100)        # Teacher's full name
    subject = models.CharField(max_length=100)     # Subject the teacher teaches
    experience = models.IntegerField()             # Years of teaching experience

    def __str__(self):
        return self.name
 