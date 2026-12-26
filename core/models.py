from django.db import models


class BaseModel(models.Model):
    name = models.CharField(
        'Название',
        max_length=100,
        unique=True
    )
    description = models.TextField(
        'Описание',
        blank=True
    )

    class Meta:
        abstract = True
        ordering = ['name']
    
    def __str__(self):
        return self.name
