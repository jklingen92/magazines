from django.db import models


class Publisher(models.Model):
    name = models.CharField(max_length=200)
    website = models.URLField(blank=True)
    # Key into the (future) publisher-adapter registry.
    adapter = models.CharField(max_length=100, blank=True)
    max_pause_days = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return self.name


class Magazine(models.Model):
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE, related_name='magazines')
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    cover_image_url = models.URLField(blank=True)
    issues_per_year = models.PositiveSmallIntegerField(null=True, blank=True)
    genre_tags = models.JSONField(default=list, blank=True)

    def __str__(self):
        return self.title
