from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.contrib import messages
from django.shortcuts import redirect
from django.db.models import Q

from .models import UserRecord
from .forms import UserRecordForm, UserRecordSearchForm
from .services import create_user_record
from apps.audit.middleware import get_client_ip


class UserRecordListView(LoginRequiredMixin, ListView):
    model = UserRecord
    template_name = 'users/list.html'
    context_object_name = 'records'
    paginate_by = 25

    def get_queryset(self):
        qs = UserRecord.objects.select_related('campaign', 'campaign__created_by').all()

        form = UserRecordSearchForm(self.request.GET)
        if form.is_valid():
            if form.cleaned_data.get('user_id'):
                qs = qs.filter(user_id__icontains=form.cleaned_data['user_id'])
            if form.cleaned_data.get('campaign'):
                qs = qs.filter(campaign=form.cleaned_data['campaign'])
            if form.cleaned_data.get('transaction_id'):
                qs = qs.filter(transaction_id__icontains=form.cleaned_data['transaction_id'])
            if form.cleaned_data.get('date_from'):
                qs = qs.filter(created_at__date__gte=form.cleaned_data['date_from'])
            if form.cleaned_data.get('date_to'):
                qs = qs.filter(created_at__date__lte=form.cleaned_data['date_to'])

        sort = self.request.GET.get('sort', '-created_at')
        allowed_sorts = ['user_id', '-user_id', 'transaction_id', '-transaction_id',
                         'created_at', '-created_at', 'campaign', '-campaign']
        if sort in allowed_sorts:
            qs = qs.order_by(sort)

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['search_form'] = UserRecordSearchForm(self.request.GET)
        ctx['total_count'] = self.get_queryset().count()
        ctx['sort'] = self.request.GET.get('sort', '-created_at')
        return ctx


class UserRecordDetailView(LoginRequiredMixin, DetailView):
    model = UserRecord
    template_name = 'users/detail.html'
    context_object_name = 'record'

    def get_queryset(self):
        return UserRecord.objects.select_related('campaign', 'campaign__created_by').all()


class UserRecordCreateView(PermissionRequiredMixin, CreateView):
    permission_required = 'users.add_userrecord'
    model = UserRecord
    form_class = UserRecordForm
    template_name = 'users/create.html'
    success_url = reverse_lazy('users:list')

    def form_valid(self, form):
        try:
            record = create_user_record(
                user_id=form.cleaned_data['user_id'],
                campaign=form.cleaned_data['campaign'],
                transaction_id=form.cleaned_data['transaction_id'],
                created_by=self.request.user,
                ip_address=get_client_ip(self.request),
            )
            messages.success(self.request, f'Kullanıcı kaydı başarıyla oluşturuldu. (ID: {record.id})')
            return redirect(self.success_url)
        except Exception as e:
            form.add_error(None, str(e))
            return self.form_invalid(form)


class UserRecordSearchView(LoginRequiredMixin, ListView):
    model = UserRecord
    template_name = 'users/search.html'
    context_object_name = 'records'
    paginate_by = 25

    def get_queryset(self):
        qs = UserRecord.objects.select_related('campaign').none()

        form = UserRecordSearchForm(self.request.GET)
        has_filter = any([
            self.request.GET.get('user_id'),
            self.request.GET.get('campaign'),
            self.request.GET.get('transaction_id'),
            self.request.GET.get('date_from'),
            self.request.GET.get('date_to'),
        ])

        if has_filter and form.is_valid():
            qs = UserRecord.objects.select_related('campaign').all()
            if form.cleaned_data.get('user_id'):
                qs = qs.filter(user_id__icontains=form.cleaned_data['user_id'])
            if form.cleaned_data.get('campaign'):
                qs = qs.filter(campaign=form.cleaned_data['campaign'])
            if form.cleaned_data.get('transaction_id'):
                qs = qs.filter(transaction_id__icontains=form.cleaned_data['transaction_id'])
            if form.cleaned_data.get('date_from'):
                qs = qs.filter(created_at__date__gte=form.cleaned_data['date_from'])
            if form.cleaned_data.get('date_to'):
                qs = qs.filter(created_at__date__lte=form.cleaned_data['date_to'])

        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['search_form'] = UserRecordSearchForm(self.request.GET)
        ctx['total_count'] = self.get_queryset().count()
        ctx['searched'] = any([
            self.request.GET.get('user_id'),
            self.request.GET.get('campaign'),
            self.request.GET.get('transaction_id'),
            self.request.GET.get('date_from'),
            self.request.GET.get('date_to'),
        ])
        return ctx
