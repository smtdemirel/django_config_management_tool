from django.contrib import admin
from .models import Campaign


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('id', 'campaign_id', 'campaign_end_time', 'created_by', 'is_archived', 'created_at')
    list_filter = ('is_archived', 'created_at')
    search_fields = ('campaign_id', 'created_by__username')
    readonly_fields = ('created_at', 'updated_at')
    raw_id_fields = ('created_by',)

    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)
