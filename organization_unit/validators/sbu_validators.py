import re
from django.core.exceptions import ValidationError

def validate_sbu_code(value):
    if not re.fullmatch(r'^SBU-[A-Z0-9]+$', value):
        raise ValidationError("SBU code must follow format: SBU-XXXX.")