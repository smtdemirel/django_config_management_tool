from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class AuditLog(models.Model):
    ACTION_CHOICES = [
        ('LOGIN', 'Giriş'),
        ('LOGOUT', 'Çıkış'),
        ('USER_CREATE', 'Kullanıcı Oluşturma'),
        ('USER_UPDATE', 'Kullanıcı Güncelleme'),
        ('USER_DELETE', 'Kullanıcı Silme'),
        ('CAMPAIGN_CREATE', 'Kampanya Oluşturma'),
        ('CAMPAIGN_UPDATE', 'Kampanya Güncelleme'),
        ('CAMPAIGN_DELETE', 'Kampanya Silme'),
        ('PERMISSION_CHANGE', 'Yetki Değişikliği'),
    ]

    user = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name='Kullanıcı'
    )
    action = models.CharField(max_length=30, choices=ACTION_CHOICES, verbose_name='İşlem')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='Zaman')
    ip_address = models.GenericIPAddressField(null=True, blank=True, verbose_name='IP Adresi')
    related_object_id = models.CharField(max_length=100, blank=True, verbose_name='İlgili Nesne ID')
    description = models.TextField(blank=True, verbose_name='Açıklama')

    class Meta:
        db_table = 'audit_logs'
        verbose_name = 'Denetim Kaydı'
        verbose_name_plural = 'Denetim Kayıtları'
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['user', 'timestamp']),
            models.Index(fields=['action']),
        ]

    def __str__(self):
        user_str = self.user.username if self.user else 'Anonim'
        return f'{user_str} - {self.get_action_display()} - {self.timestamp}'
