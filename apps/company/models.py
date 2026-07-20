from django.db import models

from apps.common.models import BaseModel
from .constants import (
    COMPANY_INDUSTRIES,
    COMPANY_SIZES,
    DEFAULT_TIMEZONE,
    DEFAULT_CURRENCY,
)

class Company(BaseModel):
    name = models.CharField(
        max_length=255,
    )

    legal_name = models.CharField(
        max_length=255,
        blank=True,
    )

    company_code = models.CharField(
        max_length=30,
        unique=True,
        editable=False,
    )
    email = models.EmailField(
        unique=True,
    )

    phone = models.CharField(
        max_length=20,
    )

    website = models.URLField(
        blank=True,
    )
    industry = models.CharField(
        max_length=50,
        choices=COMPANY_INDUSTRIES,
    )

    company_size = models.CharField(
        max_length=20,
        choices=COMPANY_SIZES,
    )
    country = models.CharField(
        max_length=100,
    )

    state = models.CharField(
        max_length=100,
    )

    city = models.CharField(
        max_length=100,
    )

    address = models.TextField()

    postal_code = models.CharField(
        max_length=20,
    )
    timezone = models.CharField(
        max_length=100,
        default=DEFAULT_TIMEZONE,
    )

    currency = models.CharField(
        max_length=10,
        default=DEFAULT_CURRENCY,
    )
    logo = models.URLField(
        blank=True,
        null=True,
    )
    is_active = models.BooleanField(
        default=True,
    )

    def __str__(self):
        return self.name