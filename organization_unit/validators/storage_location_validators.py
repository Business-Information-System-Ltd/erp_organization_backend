from django.core.exceptions import ValidationError

def validate_storage_code(value):
    if len(value) > 10:
        raise ValidationError("Storage code cannot exceed 10 characters.")

def validate_storage_type(value):
    if value not in ['ZONE', 'RACK', 'SHELF']:
        raise ValidationError("Type must be ZONE, RACK, or SHELF.")