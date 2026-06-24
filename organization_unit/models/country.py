from django.db import models
from .base import BaseModel

class Country(BaseModel):
    country_code = models.CharField(max_length=3, unique=True)
    country_name = models.CharField(max_length=50)
    country_short_code = models.CharField(max_length=3)

    class Meta:
        db_table = "org_countries"

    def __str__(self):
        return self.country_name