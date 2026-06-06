from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name

class Jersey(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='jerseys')
    name = models.CharField(max_length=200)
    team = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    badge_color = models.CharField(max_length=20, default='#gold')
    primary_color = models.CharField(max_length=20, default='#ffffff')
    secondary_color = models.CharField(max_length=20, default='#000000')
    accent_color = models.CharField(max_length=20, default='#ff0000')
    season = models.CharField(max_length=20, default='2024/25')
    is_featured = models.BooleanField(default=False)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'jerseys'
