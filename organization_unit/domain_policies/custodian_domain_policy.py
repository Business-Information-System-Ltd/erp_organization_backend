# custodian_domain_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class CustodianPolicy:
    
    def validate_create(self, data):
        if not data.get('custodian_id'):
            raise BusinessValidationError("Custodian ID is required.")
        if not data.get('custodian_name'):
            raise BusinessValidationError("Custodian name is required.")
        if not data.get('custodian_type'):
            raise BusinessValidationError("Custodian type is required.")
        return True
    
    def validate_update(self, data):
        if data.get('custodian_id') and len(data.get('custodian_id')) > 50:
            raise BusinessValidationError("Custodian ID cannot exceed 50 characters.")
        return True
    
   