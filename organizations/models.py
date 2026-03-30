from django.db import models

class Organization(models.Model):
    """Модель для громадських організацій"""
    name = models.CharField(max_length=255, verbose_name="Назва організації")
    description = models.TextField(verbose_name="Опис", blank=True)
    volunteers_count = models.PositiveIntegerField(default=0, verbose_name="Кількість волонтерів")

    def __str__(self):
        return self.name

class Resource(models.Model):
    """Модель для ресурсів організації"""
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='resources', verbose_name="Організація")
    name = models.CharField(max_length=255, verbose_name="Назва ресурсу")
    description = models.TextField(verbose_name="Опис ресурсу", blank=True)

    def __str__(self):
        return f"{self.name} ({self.organization.name})"

class Project(models.Model):
    """Модель для проектів організації"""
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='projects', verbose_name="Організація")
    title = models.CharField(max_length=255, verbose_name="Назва проекту")
    description = models.TextField(verbose_name="Опис проекту")

    def __str__(self):
        return self.title

class DonationCampaign(models.Model):
    """Модель для зборів пожертв організації"""
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='campaigns', verbose_name="Організація")
    title = models.CharField(max_length=255, verbose_name="Назва збору")
    description = models.TextField(verbose_name="Опис збору")
    goal_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цільова сума (грн)")
    current_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Зібрана сума (грн)")

    def __str__(self):
        return f"{self.title} ({self.organization.name})"