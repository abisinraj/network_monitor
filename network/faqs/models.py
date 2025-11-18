from django.db import models

# Create your models here.
class Faqs(models.Model):
    faqs_id = models.AutoField(primary_key=True)
    faqs_question = models.CharField(max_length=100)
    faqs_answer = models.CharField(max_length=200)
    support_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'faqs'