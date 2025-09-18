from django.db import models
# Create your models here.
class librarybooks(models.Model):
    lno=models.IntegerField(primary_key=True)
    title=models.CharField(max_length=100)
    author=models.CharField(max_length=100)
    year=models.IntegerField()

class details(models.Model):
    loginid=models.CharField(max_length=20)
    passwords=models.CharField(max_length=20)


class collection(models.Model):
    title=models.CharField(max_length=100)
    author=models.CharField(max_length=100)
    
    