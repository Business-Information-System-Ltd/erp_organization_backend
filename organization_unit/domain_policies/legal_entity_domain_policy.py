import re
from organization_unit.common.exceptions.exceptions import BusinessValidationError


class LegalEntityDomainPolicy:

    def validate_create(self, data):
        self._validate_code_format(data)
        self._validate_registration(data)
        self._validate_tax(data)

    def validate_update(self, data):
        self._validate_code_format(data)
        self._validate_registration(data)
        self._validate_tax(data)

    def _validate_code_format(self, data):
        code = data.get("legal_entity_code")
        pattern = r'^[A-Z0-9_-]+$'

        if code and not re.fullmatch(pattern, code):
            raise BusinessValidationError(
                "Invalid legal entity code format",
                code="INVALID_LEGAL_ENTITY_CODE"
            )

    def _validate_registration(self, data):
        reg = data.get("registration_number")
        if reg and not re.fullmatch(r'^\d{9}$', reg):
            raise BusinessValidationError(
                "Registration number must be 9 digits",
                code="INVALID_REG_NO"
            )

    def _validate_tax(self, data):
        tax = data.get("tax_registration_number")
        if tax and not re.fullmatch(r'^TIN-\d{6}$', tax):
            raise BusinessValidationError(
                "Tax number must be TIN-XXXXXX",
                code="INVALID_TAX_NO"
            )