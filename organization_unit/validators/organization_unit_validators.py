# import re
# from django.core.exceptions import ValidationError

# def validate_unit_code(value):
#     """
#     Unit code format: UNIT-001 or ORG_123
#     """
#     pattern = r'^[A-Z0-9_-]+$'
#     if not re.fullmatch(pattern, value):
#         raise ValidationError(
#             "Unit code must contain only uppercase letters, numbers, underscores, or hyphens."
#         )

# def validate_unit_name(value):
#     """
#     Unit name validation: length check
#     """
#     if len(value) < 2:
#         raise ValidationError("Unit name must be at least 2 characters long.")

# def validate_effective_dates(data):
#     """
#     Validation logic for effective_from and effective_to
#     """
#     start_date = data.get("effective_from")
#     end_date = data.get("effective_to")

#     if start_date and end_date and start_date > end_date:
#         raise ValidationError("Effective From date cannot be later than Effective To date.")
import re
from django.core.exceptions import ValidationError

def validate_unit_code(value):
    pattern = r'^[A-Z0-9_-]+$'
    if not re.fullmatch(pattern, value):
        raise ValidationError("Unit code must contain only uppercase letters, numbers, underscores, or hyphens.")

def validate_unit_name(value):
    if len(value) < 2:
        raise ValidationError("Unit name must be at least 2 characters long.")

def validate_effective_dates(data):
    start_date = data.get("effective_from")
    end_date = data.get("effective_to")
    if start_date and end_date and start_date > end_date:
        raise ValidationError("Effective From date cannot be later than Effective To date.")