from rest_framework import serializers
from .models import Task, Status


class TaskSerializer(serializers.ModelSerializer):
    # Accept status as string (input only)
    status_name = serializers.CharField(
        write_only=True,
        required=False
    )

    # Return status ID
    status = serializers.PrimaryKeyRelatedField(
        read_only=True
    )

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "status",
            "status_name",
            "created_at",
            "updated_at",
        ]

    def create(self, validated_data):
        status_value = validated_data.pop("status", "Pending")

        status_obj, _ = Status.objects.get_or_create(
            status=status_value
        )

        task = Task.objects.create(
            status=status_obj,
            **validated_data
        )
        return task

    def validate_status(self, value):
        valid_statuses = ["Pending", "Completed"]
        if value not in valid_statuses:
            raise serializers.ValidationError(
                "Status must be either Pending or Completed"
            )
        return value
    

class StatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Status
        fields = "__all__"
