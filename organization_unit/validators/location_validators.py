from django.core.exceptions import ValidationError
import re

def validate_location_code(value):
    if not re.fullmatch(r'^[A-Z0-9_-]{3,20}$', value):
        raise ValidationError("Code must be 3-20 chars (Upper, Numbers, _, -).")

def validate_severity(value):
    if value not in ['Error', 'Warning']:
        raise ValidationError("Severity must be 'Error' or 'Warning'.")