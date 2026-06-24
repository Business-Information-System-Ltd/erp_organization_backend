import re

from django.core.exceptions import ValidationError


def validate_organization_code(value):
    """
    ABC_BANK
    
    """

    pattern = r'^[A-Z0-9_-]+$'

    if not re.fullmatch(pattern, value):
        raise ValidationError(
            (
                "Code must contain only "
                "uppercase letters "
                "underscore (_)."
            )
        )


def validate_registration_no(value):
    """
    123456789
    """

    pattern = r'^\d{9}$'

    if not re.fullmatch(pattern, value):
        raise ValidationError(
            (
                "Registration number must "
                "contain exactly 9 digits."
            )
        )


def validate_tax_registration_no(value):
    """
    TIN-001122
    """

    pattern = r'^TIN-\d{6}$'

    if not re.fullmatch(pattern, value):
        raise ValidationError(
            (
                "Tax registration number "
                "must be in format "
                "TIN-001122."
            )
        )