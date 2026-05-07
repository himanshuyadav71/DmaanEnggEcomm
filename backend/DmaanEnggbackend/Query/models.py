from django.db import models

class Query(models.Model):
 
    name = models.CharField(max_length=50, null=False, blank=False)
    email = models.EmailField(primary_key=True, null=False, blank=False)
    phone = models.CharField(max_length=15, null=False, blank=False)
    password = models.CharField(max_length=150, null=False, blank=False)
    subject = models.CharField(max_length=200, null=False, blank=False)
    description = models.CharField(max_length=2000, null=False, blank=False)


    class Meta:
        db_table = 'query' 
     