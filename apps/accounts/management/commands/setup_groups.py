from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType


class Command(BaseCommand):
    help = 'Admin, Operator ve ReadOnly gruplarını ve izinlerini oluşturur.'

    def handle(self, *args, **options):
        self._setup_admin_group()
        self._setup_operator_group()
        self._setup_readonly_group()
        self.stdout.write(self.style.SUCCESS('Gruplar ve izinler başarıyla oluşturuldu.'))

    def _get_permission(self, app_label, codename):
        try:
            return Permission.objects.get(content_type__app_label=app_label, codename=codename)
        except Permission.DoesNotExist:
            self.stdout.write(self.style.WARNING(f'İzin bulunamadı: {app_label}.{codename}'))
            return None

    def _setup_admin_group(self):
        group, _ = Group.objects.get_or_create(name='Admin')
        perms = [
            ('campaigns', 'add_campaign'),
            ('campaigns', 'change_campaign'),
            ('campaigns', 'view_campaign'),
            ('users', 'add_userrecord'),
            ('users', 'change_userrecord'),
            ('users', 'view_userrecord'),
            ('users', 'delete_userrecord'),
            ('audit', 'view_auditlog'),
        ]
        self._assign_permissions(group, perms)
        self.stdout.write(f'  Admin grubu: {len(perms)} izin atandı.')

    def _setup_operator_group(self):
        group, _ = Group.objects.get_or_create(name='Operator')
        perms = [
            ('campaigns', 'view_campaign'),
            ('users', 'add_userrecord'),
            ('users', 'view_userrecord'),
        ]
        self._assign_permissions(group, perms)
        self.stdout.write(f'  Operator grubu: {len(perms)} izin atandı.')

    def _setup_readonly_group(self):
        group, _ = Group.objects.get_or_create(name='ReadOnly')
        perms = [
            ('campaigns', 'view_campaign'),
            ('users', 'view_userrecord'),
        ]
        self._assign_permissions(group, perms)
        self.stdout.write(f'  ReadOnly grubu: {len(perms)} izin atandı.')

    def _assign_permissions(self, group, perm_tuples):
        for app_label, codename in perm_tuples:
            perm = self._get_permission(app_label, codename)
            if perm:
                group.permissions.add(perm)
