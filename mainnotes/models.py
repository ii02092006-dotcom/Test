from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse

class Note(models.Model):
    title = models.CharField(max_length=255, verbose_name='Заголовок')
    content = models.TextField(blank = True, verbose_name='Содержимое')
    folder = models.ForeignKey('Folder', on_delete=models.CASCADE, null=True, blank=True, related_name='notes', verbose_name='Папка')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes', verbose_name='Владелец')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата обновления')
    is_archived = models.BooleanField(default=False, verbose_name=' архиве')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заметка'
        verbose_name_plural = 'Заметка'
        indexes =[
            models.Index(fields=['owner']),
            models.Index(fields=['folder']),
            models.Index(fields=['created_at']),
            models.Index(fields=['is_archived']),
        ]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('note_detail', args=[str(self.pk)])

    def get_folder_path(self):
        if self.folder:
            return self.folder.get_full_path()
        return 'Корень'

    def can_edit(self, user):
        return self.owner == user

class Folder(models.Model):
    name = models.CharField(max_length=255, verbose_name='Название папки')
    parent = models.ForeignKey(to='self', null=True, blank=True, on_delete=models.CASCADE)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='folders')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        verbose_name='Папка'
        verbose_name_plural='Папка'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('folder_detail', args=[str(self.pk)])
# Create your models here.
