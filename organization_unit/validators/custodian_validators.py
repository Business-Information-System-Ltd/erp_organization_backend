from django.core.exceptions import ValidationError

def validate_custodian_id(value):
    if not value.isalnum() or len(value) < 3:
        raise ValidationError("ID must be alphanumeric and at least 3 chars.")

def validate_custodian_type(value):
    allowed = ['EMPLOYEE', 'DEPARTMENT', 'BRANCH', 'EXTERNAL_PARTY']
    if value not in allowed:
        raise ValidationError(f"Type must be one of {allowed}.")