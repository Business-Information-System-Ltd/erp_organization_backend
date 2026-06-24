import re
from django.core.exceptions import ValidationError

def validate_country_code(value):
    if not re.fullmatch(r'^[A-Z]{2,3}$', value):
        raise ValidationError("Country code must be 2 or 3 uppercase letters.")