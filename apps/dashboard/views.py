from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.db.models import Count

from apps.campaigns.models import Campaign
from apps.users.models import UserRecord


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)

        ctx['total_users'] = UserRecord.objects.count()
        ctx['total_campaigns'] = Campaign.objects.filter(is_archived=False).count()
        ctx['total_archived'] = Campaign.objects.filter(is_archived=True).count()

        ctx['campaign_user_distribution'] = (
            Campaign.objects
            .filter(is_archived=False)
            .annotate(user_count=Count('user_records'))
            .order_by('-user_count')[:10]
        )

        ctx['recent_users'] = (
            UserRecord.objects
            .select_related('campaign')
            .order_by('-created_at')[:10]
        )

        ctx['recent_campaigns'] = (
            Campaign.objects
            .select_related('created_by')
            .filter(is_archived=False)
            .order_by('-created_at')[:5]
        )

        return ctx
