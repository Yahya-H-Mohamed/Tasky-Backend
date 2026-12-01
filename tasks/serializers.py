from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """Serializer for creating and displaying tasks."""

    owner = serializers.ReadOnlyField(source='owner.username')
    is_overdue = serializers.BooleanField(read_only=True)

    class Meta:
        model = Task
        fields = [
            'id',
            'owner',
            'title',
            'description',
            'due_date',
            'priority',
            'category',
            'status',
            'is_overdue',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'owner',
            'is_overdue',
            'created_at',
            'updated_at',
        ]