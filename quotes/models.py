from django.db import models
from django.core.exceptions import ValidationError

class Source(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Quote(models.Model):
    text = models.TextField(unique=True)
    source = models.ForeignKey(Source, on_delete=models.CASCADE, related_name="quotes")
    weight = models.PositiveIntegerField(default=1)
    views = models.PositiveIntegerField(default=0)
    likes = models.IntegerField(default=0)
    dislikes = models.IntegerField(default=0)

    def clean(self):
        if self.source.quotes.exclude(pk=self.pk).count() >= 3:
            raise ValidationError(f"У источника '{self.source}' уже есть 3 цитаты.")

    def __str__(self):
        return f"{self.text[:50]}..."
