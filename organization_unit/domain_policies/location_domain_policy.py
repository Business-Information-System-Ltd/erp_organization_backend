# location_type_domain_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class LocationPolicy:
    
    def validate_create(self, data):
        if not data.get('location_type_code'):
            raise BusinessValidationError("Location type code is required.")
        if not data.get('location_type_name'):
            raise BusinessValidationError("Location type name is required.")
        return True
    
    def validate_update(self, data):
        if data.get('location_type_code') and len(data.get('location_type_code')) > 50:
            raise BusinessValidationError("Location type code cannot exceed 50 characters.")
        return True
    