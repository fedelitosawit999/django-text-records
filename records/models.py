from django.db import models

class TextRecord(models.Model):
    content = models.TextField()

    def __str__(self):
        return self.content[:50]  # show first 50 chars