from django import forms
from .models import DonationCampaign

class DonationCampaignForm(forms.ModelForm):
    class Meta:
        model = DonationCampaign
        fields = ['organization', 'title', 'description', 'goal_amount', 'current_amount']