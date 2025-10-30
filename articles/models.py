from django.db import models


class Article(models.Model):
    title = models.CharField(max_length=500)
    original_content = models.TextField()
    plain_text_content = models.TextField()
    source_url = models.URLField(unique=True, max_length=1000)
    publication_date = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Articles"
        ordering = ['-created_at']

    def __str__(self):
        return self.title
