from django.db import models

class Task(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'В процессе'),
        ('done', 'Сделано')
    ]

    description = models.TextField(max_length=1000, null=False, blank=False, verbose_name='Описание')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', null=False, blank=False, verbose_name='Статус')
    due_date = models.DateField(null=True, blank=True, default=None, verbose_name='Дата выполнения')

    def __str__(self):
        return f'{self.pk}. {self.description[:30]}'