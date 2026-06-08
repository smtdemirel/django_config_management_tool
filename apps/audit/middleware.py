from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from .services import log_action


def get_client_ip(request):
    x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded:
        return x_forwarded.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')


@receiver(user_logged_in)
def on_user_login(sender, request, user, **kwargs):
    log_action(
        user=user,
        action='LOGIN',
        ip_address=get_client_ip(request),
        description=f'{user.username} sisteme giriş yaptı.',
    )


@receiver(user_logged_out)
def on_user_logout(sender, request, user, **kwargs):
    if user:
        log_action(
            user=user,
            action='LOGOUT',
            ip_address=get_client_ip(request),
            description=f'{user.username} sistemden çıkış yaptı.',
        )


class AuditLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)
