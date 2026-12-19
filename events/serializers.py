from rest_framework import serializers

from users.models import User

from .models import Category, Event


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']


class OrganizerSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email']


class EventSerializer(serializers.ModelSerializer):
    category_detail = CategorySerializer(source='category', read_only=True)
    organizer_detail = OrganizerSerializer(source='organizer', read_only=True)

    class Meta:
        model = Event
        fields = [
            'id',
            'title',
            'description',
            'category',
            'category_detail',
            'organizer',
            'organizer_detail',
            'attendees',
            'price',
            'max_capacity',
            'is_active',
            'created_at',
        ]
        read_only_fields = ['created_at']
