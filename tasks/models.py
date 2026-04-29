from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Task(models.Model):
    STATUS_CHOICES = (
        ('open', 'Открыта'),
        ('in_progress', 'В процессе'),
        ('done', 'Завершена'),
    )

    CATEGORY_CHOICES = (
        ('eco', 'Экология'),
        ('animals', 'Помощь животным'),
        ('social', 'Социальная помощь'),
        ('other', 'Другое'),
    )

    title = models.CharField(max_length=200, verbose_name="Название задачи")
    description = models.TextField(verbose_name="Описание")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other', verbose_name="Категория")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open', verbose_name="Статус")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks', verbose_name="Автор")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('task_detail', kwargs={'pk': self.pk})