

from django.db import models

class General(models.Model):
    key = models.CharField(max_length=20)
    value1 = models.CharField(max_length=20)
    value2 = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'general'

    def __str__(self):
        return f"{self.key}: {self.value1}, {self.value2}"


