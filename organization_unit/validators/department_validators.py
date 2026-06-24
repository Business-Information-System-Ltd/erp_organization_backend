import re
from django.core.exceptions import ValidationError

def validate_dept_code(value):
    if not re.fullmatch(r'^[A-Z0-9_]{2,8}$', value):
        raise ValidationError("Department code must be 2-8 uppercase alphanumeric characters.")