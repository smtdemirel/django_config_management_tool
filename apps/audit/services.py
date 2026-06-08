from .models import AuditLog


def log_action(user, action, ip_address=None, related_object_id='', description=''):
    AuditLog.objects.create(
        user=user,
        action=action,
        ip_address=ip_address,
        related_object_id=str(related_object_id),
        description=description,
    )
