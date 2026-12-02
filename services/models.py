from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120, unique=True)
    head_name = models.CharField(max_length=120)
    employees_count = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class OfficeLocation(models.Model):
    country = models.CharField(max_length=80)
    city = models.CharField(max_length=80)
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=40)
    email = models.EmailField()
    is_headquarters = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.country} ({self.city})'


class ServiceSolution(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=150, unique=True)
    category = models.CharField(max_length=80)
    description = models.TextField()
    price_from = models.DecimalField(max_digits=10, decimal_places=2)
    sla_percent = models.FloatField(default=99.9)

    def __str__(self):
        return self.title


class NewsPost(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    category = models.CharField(max_length=80)
    content = models.TextField()
    published_at = models.DateField()
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class ClientInquiry(models.Model):
    client_name = models.CharField(max_length=120)
    company_name = models.CharField(max_length=150)
    email = models.EmailField()
    service = models.ForeignKey(
        ServiceSolution,
        on_delete=models.CASCADE,
        related_name='inquiries',
    )
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.client_name} ({self.company_name})'
