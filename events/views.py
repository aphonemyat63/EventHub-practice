from rest_framework import viewsets, filters
from .models import Category, Event
from .serializers import CategorySerializer, EventSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        "title",
        "description",
        "category__name"
    ]

    ordering_fields = [
        "price",
        "event_date",
        "registered_attendees"
    ]

    def get_queryset(self):
        queryset = Event.objects.select_related(
            "category", "organizer"
        ).prefetch_related("attendees")

        category = self.request.query_params.get("category")
        is_active = self.request.query_params.get("is_active")

        if category:
            queryset = queryset.filter(
                category__slug=category
            )

        if is_active is not None:
            queryset = queryset.filter(
                is_active=is_active.lower() == "true"
            )

        return queryset
