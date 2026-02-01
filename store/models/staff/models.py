from django.db import models

class Staff(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    # store hashed password
    password = models.CharField(max_length=128, blank=True)

    def __str__(self):
        return self.name
