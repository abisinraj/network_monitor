from django.db import models

# Create your models here.
class Feedback(models.Model):
    feedback_id = models.AutoField(primary_key=True)
    feedback = models.CharField(max_length=200)
    user_id = models.CharField(max_length=45)
    time = models.TimeField()
    date = models.DateField()

    class Meta:
        managed = False
        db_table = 'feedback'
