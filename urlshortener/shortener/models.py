from django.db import models

from .constants import (DEFAULT_USAGE_COUNT,
                        MAX_ORIGINAL_URL_LENGHT,
                        MAX_SLUG_LENGHT,
                        )


class ShortURL(models.Model):
    """ShortURL model."""
    original_url = models.URLField(max_length=MAX_ORIGINAL_URL_LENGHT)
    slug = models.SlugField(max_length=MAX_SLUG_LENGHT, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    usage_count = models.PositiveIntegerField(default=DEFAULT_USAGE_COUNT)
    is_active = models.BooleanField(default=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ('-created_at',)

    def __str__(self):
        return f'{self.slug}'
