import re
from django.core.exceptions import ValidationError

def validate_cc_code(value):
    if not re.fullmatch(r'^CC-\d{4}$', value):
        raise ValidationError("Cost Center code must be in format: CC-XXXX.")