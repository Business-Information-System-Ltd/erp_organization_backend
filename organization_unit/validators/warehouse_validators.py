import re
from django.core.exceptions import ValidationError

def validate_warehouse_code(value):
    if not re.fullmatch(r'^[A-Z0-9]{3,10}$', value):
        raise ValidationError("Warehouse code must be 3-10 uppercase alphanumeric chars.")

def validate_capacity(value):
    if value < 0:
        raise ValidationError("Capacity cannot be negative.")