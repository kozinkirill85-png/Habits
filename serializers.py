from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Habit


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )
        return user


class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = [
            'id', 'user', 'place', 'time', 'action',
            'is_pleasant', 'related_habit', 'frequency',
            'reward', 'execution_time', 'is_public',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['user', 'created_at', 'updated_at']

    def validate(self, data):
        if data.get('reward') and data.get('related_habit'):
            raise serializers.ValidationError(
                "Нельзя указать одновременно вознаграждение и связанную привычку."
            )

        if data.get('is_pleasant'):
            if data.get('reward'):
                raise serializers.ValidationError(
                    "Приятная привычка не может иметь вознаграждение."
                )
            if data.get('related_habit'):
                raise serializers.ValidationError(
                    "Приятная привычка не может быть связана с другой."
                )

        related = data.get('related_habit')
        if related and not related.is_pleasant:
            raise serializers.ValidationError(
                "В качестве связанной привычки можно выбрать только 'Приятную' привычку."
            )

        if data.get('execution_time') and data.get('execution_time') > 120:
            raise serializers.ValidationError(
                "Время на выполнение не должно превышать 120 секунд."
            )

        if data.get('frequency') and data.get('frequency') > 7:
            raise serializers.ValidationError(
                "Нельзя выполнять привычку реже, чем 1 раз в 7 дней."
            )

        return data