from organization_unit.common.exceptions.exceptions import (
    BusinessValidationError
)
import re 
class CostCenterDomainPolicy:
    def validate_create(self, data):
        if not data.get("legal_entity"):
            raise BusinessValidationError("Cost center must belong to a legal entity.")