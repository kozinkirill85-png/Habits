# habits/models.py
from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class Habit(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='habits',
        verbose_name='Пользователь'
    )
    place = models.CharField(max_length=255, verbose_name='Место')
    time = models.TimeField(verbose_name='Время выполнения')
    action = models.CharField(max_length=255, verbose_name='Действие')

    is_pleasant = models.BooleanField(
        default=False,
        verbose_name='Приятная привычка'
    )

    related_habit = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={'is_pleasant': True},
        verbose_name='Связанная привычка'
    )

    frequency = models.PositiveIntegerField(
        default=1,
        verbose_name='Периодичность (в днях)'
    )

    reward = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name='Вознаграждение'
    )

    execution_time = models.PositiveIntegerField(
        verbose_name='Время на выполнение (сек)'
    )

    is_public = models.BooleanField(
        default=False,
        verbose_name='Публичная привычка'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Привычка'
        verbose_name_plural = 'Привычки'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username}: {self.action}"

    def clean(self):
        if self.reward and self.related_habit:
            raise ValidationError({
                'reward': 'Нельзя указать одновременно вознаграждение и связанную привычку',
                'related_habit': 'Нельзя указать одновременно вознаграждение и связанную привычку'
            })

        if self.is_pleasant:
            if self.reward:
                raise ValidationError({
                    'reward': 'Приятная привычка не может иметь вознаграждение'
                })
            if self.related_habit:
                raise ValidationError({
                    'related_habit': 'Приятная привычка не может быть связана с другой'
                })

        if self.related_habit and not self.related_habit.is_pleasant:
            raise ValidationError({
                'related_habit': 'Связанная привычка должна быть приятной'
            })

        if self.execution_time > 120:
            raise ValidationError({
                'execution_time': 'Время выполнения не должно превышать 120 секунд'
            })

        if self.frequency > 7:
            raise ValidationError({
                'frequency': 'Нельзя выполнять привычку реже 1 раза в 7 дней'
            })

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)