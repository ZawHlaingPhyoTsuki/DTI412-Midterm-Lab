from rest_framework import viewsets

from .models import Event
from .serializers import EventSerializer


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer

    def get_queryset(self):
        # Uses custom manager: select_related('category','organizer') avoids N+1.
        qs = Event.objects.active_with_details()
        category = self.request.query_params.get('category')  # slug
        max_price = self.request.query_params.get('max_price')
        is_active = self.request.query_params.get('is_active')

        if category:
            qs = qs.filter(category__slug=category)
        if max_price:
            qs = qs.filter(price__lte=max_price)
        if is_active is not None:
            qs = qs.filter(is_active=is_active.lower() == 'true')
        return qs.order_by('-created_at')
