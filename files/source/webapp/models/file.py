from collections import defaultdict

from django.contrib.auth import get_user_model
from django.db import models
from webapp.validators import MinLengthValidator


class File(models.Model):
    TYPES = (
        ('general', 'Общий'),
        ('hidden', 'Скрытый'),
        ('access_link', 'Доступ по ссылке'),
        ('private', 'Приватный'),
    )
    access = models.CharField(max_length=20, choices=TYPES, default='general')
    title = models.CharField(max_length=50, null=False, blank=False, verbose_name="Заголовок")
    file = models.FileField(null=False, blank=False, verbose_name='Файл')
    author = models.ForeignKey(get_user_model(), null=True,
    blank=True, related_name='files', on_delete=models.CASCADE,verbose_name='Автор')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    def __str__(self):
        return f'{self.pk} - {self.title}'
