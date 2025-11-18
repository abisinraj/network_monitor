from django.db import models

# Create your models here.
class Query(models.Model):
    query_id = models.AutoField(primary_key=True)
    user_id = models.IntegerField()
    support_id = models.IntegerField()
    query = models.CharField(max_length=200)
    response = models.CharField(max_length=200)
    date = models.DateField()
    time = models.TimeField()
    query_image = models.CharField(max_length=1000)

    class Meta:
        managed = False
        db_table = 'query'