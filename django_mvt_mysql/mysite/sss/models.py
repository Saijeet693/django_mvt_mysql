from django.db import models
from django.urls import reverse

class Item(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='items/')
    price = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('sss:detail', args=[str(self.id)])
