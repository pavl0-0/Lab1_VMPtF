from django.shortcuts import render, redirect, get_object_or_404
from .models import Organization, DonationCampaign
from .forms import DonationCampaignForm
import csv
import json
from django.http import HttpResponse

def organization_list(request):
    organizations = Organization.objects.all()
    
    context = {'organizations': organizations}
    return render(request, 'organizations/organization_list.html', context)

def campaign_create(request):
    """Створення нового збору"""
    if request.method == 'POST':
        form = DonationCampaignForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('organization_list')
    else:
        form = DonationCampaignForm()
    
    return render(request, 'organizations/campaign_form.html', {'form': form})

def campaign_update(request, pk):
    """Редагування існуючого збору"""
    campaign = get_object_or_404(DonationCampaign, pk=pk)
    if request.method == 'POST':
        form = DonationCampaignForm(request.POST, instance=campaign)
        if form.is_valid():
            form.save()
            return redirect('organization_list')
    else:
        form = DonationCampaignForm(instance=campaign)
    
    return render(request, 'organizations/campaign_form.html', {'form': form})

def campaign_delete(request, pk):
    """Видалення збору"""
    campaign = get_object_or_404(DonationCampaign, pk=pk)
    if request.method == 'POST':
        campaign.delete()
        return redirect('organization_list')
    
    return render(request, 'organizations/campaign_confirm_delete.html', {'campaign': campaign})

def campaign_list(request):
    """Відображення списку всіх зборів з пошуком, фільтрацією та сортуванням"""
    campaigns = DonationCampaign.objects.all()
    organizations = Organization.objects.all()

    search_query = request.GET.get('q', '')
    org_filter = request.GET.get('org_filter', '')
    sort_by = request.GET.get('sort_by', '')

    if search_query:
        campaigns = campaigns.filter(title__icontains=search_query)

    if org_filter:
        campaigns = campaigns.filter(organization_id=org_filter)

    if sort_by == 'title':
        campaigns = campaigns.order_by('title')
    elif sort_by == 'goal_asc':
        campaigns = campaigns.order_by('goal_amount')
    elif sort_by == 'goal_desc':
        campaigns = campaigns.order_by('-goal_amount')

    context = {
        'campaigns': campaigns,
        'organizations': organizations,
        'search_query': search_query,
        'org_filter': org_filter,
        'sort_by': sort_by,
    }
    return render(request, 'organizations/campaign_list.html', context)

def organization_dashboard(request, pk):
    """Дашборд організації: візуалізація та експорт звіту"""
    org = get_object_or_404(Organization, pk=pk)

    if 'export' in request.GET:
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{org.name}_report.csv"'
        
        response.write('\ufeff'.encode('utf8')) 
        writer = csv.writer(response, delimiter=';')

        writer.writerow(['ЗВІТ ПРО ДІЯЛЬНІСТЬ ОРГАНІЗАЦІЇ', org.name])
        writer.writerow(['Кількість волонтерів:', org.volunteers_count])
        writer.writerow([])
        
        writer.writerow(['ПРОЕКТИ'])
        writer.writerow(['Назва', 'Опис'])
        for project in org.projects.all():
            writer.writerow([project.title, project.description])
            
        writer.writerow([])
        
        writer.writerow(['ЗБОРИ ПОЖЕРТВ'])
        writer.writerow(['Назва', 'Ціль (грн)', 'Зібрано (грн)'])
        for campaign in org.campaigns.all():
            writer.writerow([campaign.title, campaign.goal_amount, campaign.current_amount])

        return response

    campaigns = org.campaigns.all()
    
    campaign_names = [c.title for c in campaigns]
    goal_amounts = [float(c.goal_amount) for c in campaigns]
    current_amounts = [float(c.current_amount) for c in campaigns]

    context = {
        'org': org,
        'campaign_names': campaign_names,
        'goal_amounts': goal_amounts,
        'current_amounts': current_amounts,
    }
    return render(request, 'organizations/org_dashboard.html', context)