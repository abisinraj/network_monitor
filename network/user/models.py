from django.db import models

# Create your models here.
class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=45)
    last_name = models.CharField(max_length=45)
    phone = models.CharField(max_length=15)
    username = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'user'