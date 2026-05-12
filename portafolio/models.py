from django.db import models

class Portafolio(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    image = models.ImageField(
        upload_to='portafolio',
        null=True,
        blank=True
    )

    link = models.URLField(null=True, blank=True)

    created = models.DateTimeField(auto_now_add=True)

    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Portafolio'
        verbose_name_plural = 'Portafolios'