from django.db import models
from apps.campaigns.models import Campaign


class UserRecord(models.Model):
    user_id = models.CharField(max_length=255, verbose_name='Kullanıcı ID')
    campaign = models.ForeignKey(
        Campaign, on_delete=models.PROTECT,
        related_name='user_records', verbose_name='Kampanya'
    )
    transaction_id = models.CharField(max_length=255, unique=True, verbose_name='İşlem ID')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Oluşturulma Tarihi')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Güncellenme Tarihi')

    class Meta:
        db_table = 'user_records'
        verbose_name = 'Kullanıcı Kaydı'
        verbose_name_plural = 'Kullanıcı Kayıtları'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['transaction_id']),
            models.Index(fields=['campaign']),
            models.Index(fields=['user_id']),
        ]

    def __str__(self):
        return f'{self.user_id} / {self.campaign}'
