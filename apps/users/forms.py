from django import forms
from .models import UserRecord
from apps.campaigns.models import Campaign


class UserRecordForm(forms.ModelForm):
    class Meta:
        model = UserRecord
        fields = ['user_id', 'campaign', 'transaction_id']
        widgets = {
            'user_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Kullanıcı ID girin'}),
            'campaign': forms.Select(attrs={'class': 'form-select'}),
            'transaction_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'İşlem ID girin'}),
        }
        labels = {
            'user_id': 'Kullanıcı ID',
            'campaign': 'Kampanya',
            'transaction_id': 'İşlem ID',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['campaign'].queryset = Campaign.objects.filter(is_archived=False).order_by('-created_at')
        self.fields['campaign'].empty_label = 'Kampanya Seçin'


class UserRecordSearchForm(forms.Form):
    user_id = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Kullanıcı ID'}),
        label='Kullanıcı ID',
    )
    campaign = forms.ModelChoiceField(
        queryset=Campaign.objects.all().order_by('-created_at'),
        required=False,
        empty_label='Tüm Kampanyalar',
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='Kampanya',
    )
    transaction_id = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'İşlem ID'}),
        label='İşlem ID',
    )
    date_from = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        label='Başlangıç Tarihi',
    )
    date_to = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        label='Bitiş Tarihi',
    )
