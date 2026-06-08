from .models import Campaign
from apps.audit.services import log_action


def create_campaign(campaign_id, campaign_end_time, created_by, ip_address=None):
    campaign = Campaign.objects.create(
        campaign_id=campaign_id,
        campaign_end_time=campaign_end_time,
        created_by=created_by,
    )
    log_action(
        user=created_by,
        action='CAMPAIGN_CREATE',
        ip_address=ip_address,
        related_object_id=campaign.id,
        description=f'Kampanya #{campaign.campaign_id} oluşturuldu.',
    )
    return campaign


def archive_campaign(campaign, user, ip_address=None):
    campaign.is_archived = True
    campaign.save(update_fields=['is_archived', 'updated_at'])
    log_action(
        user=user,
        action='CAMPAIGN_UPDATE',
        ip_address=ip_address,
        related_object_id=campaign.id,
        description=f'Kampanya #{campaign.campaign_id} arşivlendi.',
    )
    return campaign
