import re
from django.core.exceptions import ValidationError


def validate_branch_code(value):
    if not re.fullmatch(r'^[A-Z0-9-]{3,10}$', value):
        raise ValidationError("Branch code must be 3-10 alphanumeric characters with hyphens.")