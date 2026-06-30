# facility_domain_policy.py

from organization_unit.common.exceptions.exceptions import BusinessValidationError


class FacilityPolicy:
    
    def validate_create(self, data):
        if not data.get('facilities_code'):
            raise BusinessValidationError("Facility code is required.")
        if not data.get('facilities_name'):
            raise BusinessValidationError("Facility name is required.")
        if not data.get('legal_entity'):
            raise BusinessValidationError("Legal entity is required.")
        return True
    
    def validate_update(self, data):
        if data.get('facilities_code') and len(data.get('facilities_code')) > 50:
            raise BusinessValidationError("Facility code cannot exceed 50 characters.")
        return True
    
   