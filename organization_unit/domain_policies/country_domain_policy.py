from organization_unit.common.exceptions.exceptions import (
    BusinessValidationError
)
import re 
class CountryDomainPolicy:
    def validate_create(self, data):
        self._validate_code_format(data.get("country_code"))

    def _validate_code_format(self, code):
        if code and not re.fullmatch(r'^[A-Z0-9_-]+$', code):
            raise BusinessValidationError("Invalid country code format.")