from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, View
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.urls import reverse_lazy
from django.db.models import Q

from .models import Campaign
from .forms import CampaignForm
from .services import create_campaign, archive_campaign
from apps.audit.middleware import get_client_ip


class CampaignListView(LoginRequiredMixin, ListView):
    model = Campaign
    template_name = 'campaigns/list.html'
    context_object_name = 'campaigns'
    paginate_by = 20

    def get_queryset(self):
        qs = Campaign.objects.select_related('created_by').all()

        search = self.request.GET.get('search', '').strip()
        if search:
            qs = qs.filter(
                Q(campaign_id__icontains=search) |
                Q(created_by__username__icontains=search)
            )

        archived = self.request.GET.get('archived', '')
        if archived == '1':
            qs = qs.filter(is_archived=True)
        elif archived == '0' or not archived:
            qs = qs.filter(is_archived=False)

        sort = self.request.GET.get('sort', '-created_at')
        allowed_sorts = ['campaign_id', '-campaign_id', 'campaign_end_time',
                         '-campaign_end_time', 'created_at', '-created_at']
        if sort in allowed_sorts:
            qs = qs.order_by(sort)

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['search'] = self.request.GET.get('search', '')
        ctx['sort'] = self.request.GET.get('sort', '-created_at')
        ctx['archived'] = self.request.GET.get('archived', '0')
        return ctx


class CampaignDetailView(LoginRequiredMixin, DetailView):
    model = Campaign
    template_name = 'campaigns/detail.html'
    context_object_name = 'campaign'

    def get_queryset(self):
        return Campaign.objects.select_related('created_by').all()


class CampaignCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'campaigns.add_campaign'
    model = Campaign
    form_class = CampaignForm
    template_name = 'campaigns/create.html'
    success_url = reverse_lazy('campaigns:list')

    def form_valid(self, form):
        campaign = create_campaign(
            campaign_id=form.cleaned_data['campaign_id'],
            campaign_end_time=form.cleaned_data['campaign_end_time'],
            created_by=self.request.user,
            ip_address=get_client_ip(self.request),
        )
        messages.success(self.request, f'Kampanya #{campaign.campaign_id} başarıyla oluşturuldu.')
        return redirect(self.success_url)


class CampaignArchiveView(PermissionRequiredMixin, View):
    permission_required = 'campaigns.change_campaign'

    def post(self, request, pk):
        campaign = get_object_or_404(Campaign, pk=pk)
        archive_campaign(campaign, request.user, get_client_ip(request))
        messages.success(request, f'Kampanya #{campaign.campaign_id} arşivlendi.')
        return redirect('campaigns:list')
