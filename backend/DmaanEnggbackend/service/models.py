from django.db import models
from django.core.validators import MinLengthValidator, MaxLengthValidator, URLValidator

class Service(models.Model):
    id = models.AutoField(primary_key=True)

    name = models.CharField(
        max_length=50,
        validators=[MinLengthValidator(2)],
        help_text="Enter a short name (2-50 characters)"
    )

    tag_line = models.CharField(
        max_length=200,
        validators=[MinLengthValidator(5)],
        help_text="Enter a tagline (min 5 characters)"
    )

    description = models.CharField(
        max_length=5000,
        validators=[MinLengthValidator(10)],
        help_text="Enter a description (10–5000 characters)"
    )

    link = models.CharField(
        max_length=500,
        blank=True,
        null=True,
        validators=[URLValidator()],
        help_text="Optional: Enter a valid URL"
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
