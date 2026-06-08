from .models import UserRecord
from apps.audit.services import log_action


def create_user_record(user_id, campaign, transaction_id, created_by, ip_address=None):
    record = UserRecord.objects.create(
        user_id=user_id,
        campaign=campaign,
        transaction_id=transaction_id,
    )
    log_action(
        user=created_by,
        action='USER_CREATE',
        ip_address=ip_address,
        related_object_id=record.id,
        description=f'Kullanıcı kaydı oluşturuldu: {user_id} / Kampanya #{campaign.campaign_id}',
    )
    return record
