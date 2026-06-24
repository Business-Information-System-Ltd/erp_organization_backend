from organization_unit.common.exceptions.exceptions import (
    BusinessValidationError
)
import re 
class BranchDomainPolicy:
    def validate_create(self, data):
        if not data.get('branch_code'):
            raise BusinessValidationError("Branch code is required")
        if not data.get('branch_name'):
            raise BusinessValidationError("Branch name is required")
        if not data.get('country'):
            raise BusinessValidationError("Country is required")
        # if not data.get("legal_entity"):
        #     raise BusinessValidationError("Branch must belong to a legal entity.")
        if not re.fullmatch(r'^[A-Z0-9_-]+$', data.get("branch_code", "")):
            raise BusinessValidationError("Invalid branch code format.")