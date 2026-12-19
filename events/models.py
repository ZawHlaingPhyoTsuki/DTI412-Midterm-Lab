from decimal import Decimal

from django.conf import settings
from django.db import models
from django.db.models import Count, F, Q


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class ActiveEventManager(models.Manager):
    def active_with_details(self):
        # Task 3: resolve N+1 by joining category and organizer in one query.
        return self.get_queryset().filter(is_active=True).select_related('category', 'organizer')


class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='events')
    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='organized_events'
    )
    attendees = models.ManyToManyField(
        settings.AUTH_USER_MODEL, related_name='attending_events', blank=True
    )
    price = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('0.00'))
    max_capacity = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = ActiveEventManager()

    def __str__(self):
        return self.title


# Task 3: advanced ORM lookups (business logic)
def events_under_50_or_webdev():
    """Events where price < $50.00 OR the category slug is 'webdev'."""
    return Event.objects.filter(Q(price__lt=Decimal('50.00')) | Q(category__slug='webdev'))


def events_over_capacity():
    """Events where registered attendees exceed max_capacity."""
    return Event.objects.annotate(attendee_count=Count('attendees')).filter(
        attendee_count__gt=F('max_capacity')
    )
