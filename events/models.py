
from django.db import models
from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class EventManager(models.Manager):
    def active_events(self):
        return self.filter(is_active=True).select_related(
            "category", "organizer"
        ).prefetch_related("attendees")


class Event(models.Model):
    objects = EventManager()

    title = models.CharField(max_length=200)
    description = models.TextField()

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="events"
    )

    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="organized_events"
    )

    attendees = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="attended_events",
        blank=True
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    max_capacity = models.PositiveIntegerField()
    registered_attendees = models.PositiveIntegerField(default=0)
    event_date = models.DateTimeField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
