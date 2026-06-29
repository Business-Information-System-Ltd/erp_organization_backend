
from django.core.exceptions import ValidationError
import re

def validate_facility_code(value):
    """
    Validate facility code format.
    Must start with 'FAC-' and be at least 6 characters.
    Example: FAC-001, FAC-100, etc.
    """
    if not value:
        raise ValidationError("Facility code is required.")
    
    if not value.startswith("FAC-"):
        raise ValidationError("Facility code must start with 'FAC-'.")
    
    if len(value) < 6:
        raise ValidationError("Facility code must be at least 6 characters long.")
    
    # Optional: Check format after FAC-
    code_part = value[4:]  # Get part after 'FAC-'
    if not code_part:
        raise ValidationError("Facility code must have characters after 'FAC-'.")
    
    # Optional: Only allow alphanumeric and hyphens
    if not re.match(r'^[A-Za-z0-9\-]+$', code_part):
        raise ValidationError("Facility code can only contain letters, numbers, and hyphens after 'FAC-'.")

def validate_facility_name(value):
    """
    Validate facility name.
    Must be at least 3 characters long.
    """
    if not value:
        raise ValidationError("Facility name is required.")
    
    if len(value) < 3:
        raise ValidationError("Facility name must be at least 3 characters long.")
    
    if len(value) > 100:
        raise ValidationError("Facility name must not exceed 100 characters.")

def validate_facility_type(value):
    """
    Validate facility type.
    Must be one of the allowed choices.
    """
    ALLOWED_TYPES = [
        'OFFICE', 'DATA-CENTER', 'DR-SITE', 
        'IT-ASSET-STORE', 'RECORD-STORAGE', 'BANK-CASH-VAULT'
    ]
    
    if not value:
        raise ValidationError("Facility type is required.")
    
    if value not in ALLOWED_TYPES:
        raise ValidationError(
            f"Invalid facility type. Must be one of: {', '.join(ALLOWED_TYPES)}"
        )