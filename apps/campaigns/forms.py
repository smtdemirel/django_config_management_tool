from django import forms
from .models import Campaign


class CampaignForm(forms.ModelForm):
    class Meta:
        model = Campaign
        fields = ['campaign_id', 'campaign_end_time']
        widgets = {
            'campaign_end_time': forms.DateTimeInput(
                attrs={'type': 'datetime-local', 'class': 'form-control'},
                format='%Y-%m-%dT%H:%M',
            ),
            'campaign_id': forms.NumberInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'campaign_id': 'Kampanya ID',
            'campaign_end_time': 'Bitiş Zamanı',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.campaign_end_time:
            self.fields['campaign_end_time'].initial = (
                self.instance.campaign_end_time.strftime('%Y-%m-%dT%H:%M')
            )
