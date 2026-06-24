import re
from django.core.exceptions import ValidationError

def validate_pc_code(value):
    if not re.fullmatch(r'^PC-\d{4}$', value):
        raise ValidationError("Profit Center code must be in format: PC-XXXX.")