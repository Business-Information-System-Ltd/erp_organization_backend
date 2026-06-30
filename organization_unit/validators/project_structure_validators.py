from django.core.exceptions import ValidationError

def validate_project_code(value):
    if not value.startswith("PRJ-"):
        raise ValidationError("Project code must start with 'PRJ-'.")

def validate_project_status(value):
    if value not in ['Active', 'Inactive', 'Planned']:
        raise ValidationError("Status must be Active, Inactive, or Planned.")