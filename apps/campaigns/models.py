from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Campaign(models.Model):
    campaign_id = models.IntegerField(verbose_name='Kampanya ID')
    campaign_end_time = models.DateTimeField(verbose_name='Kampanya Bitiş Zamanı')
    created_by = models.ForeignKey(
        User, on_delete=models.PROTECT,
        related_name='campaigns', verbose_name='Oluşturan'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Oluşturulma Tarihi')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Güncellenme Tarihi')
    is_archived = models.BooleanField(default=False, verbose_name='Arşivlendi')

    class Meta:
        db_table = 'campaigns'
        verbose_name = 'Kampanya'
        verbose_name_plural = 'Kampanyalar'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['campaign_id']),
            models.Index(fields=['is_archived']),
        ]

    def __str__(self):
        return f'Kampanya #{self.campaign_id}'
