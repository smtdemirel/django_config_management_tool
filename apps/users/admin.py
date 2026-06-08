from django.contrib import admin
from .models import UserRecord


@admin.register(UserRecord)
class UserRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_id', 'campaign', 'transaction_id', 'created_at')
    list_filter = ('campaign', 'created_at')
    search_fields = ('user_id', 'transaction_id')
    readonly_fields = ('created_at', 'updated_at')
    raw_id_fields = ('campaign',)
