from organization_unit.common.exceptions.exceptions import BusinessValidationError
import re

class SBUDomainPolicy:
    def validate_create(self, data):
        """
        Validate SBU creation data.
        """
        # Required fields
        if not data.get('sbu_code'):
            raise BusinessValidationError("SBU code is required")
        if not data.get('sbu_name'):
            raise BusinessValidationError("SBU name is required")
        if not data.get('sbu_type'):
            raise BusinessValidationError("SBU type is required")
        
        # Validate sbu_code format (SBU-XXXX)
        sbu_code = data.get('sbu_code')
        if sbu_code:
            if not re.match(r'^SBU-[A-Z0-9]+$', sbu_code):
                raise BusinessValidationError("SBU code must follow format: SBU-XXXX")
        
        # Validate sbu_name length
        sbu_name = data.get('sbu_name')
        if sbu_name and len(sbu_name) < 2:
            raise BusinessValidationError("SBU name must be at least 2 characters")
        if sbu_name and len(sbu_name) > 100:
            raise BusinessValidationError("SBU name must not exceed 100 characters")
        
        # Validate manager
        if not data.get('manager'):
            raise BusinessValidationError("Manager is required")
        
        # At least one of product_line_code or service_line_code
        if not data.get('product_line_code') and not data.get('service_line_code'):
            raise BusinessValidationError("At least one of Product Line or Service Line is required")
    
    def validate_update(self, data):
        """
        Validate SBU update data.
        """
        if 'sbu_code' in data and not data['sbu_code']:
            raise BusinessValidationError("SBU code cannot be empty")
        if 'sbu_name' in data and not data['sbu_name']:
            raise BusinessValidationError("SBU name cannot be empty")
        if 'sbu_type' in data and not data['sbu_type']:
            raise BusinessValidationError("SBU type cannot be empty")
        if 'manager' in data and not data['manager']:
            raise BusinessValidationError("Manager is required")
        
        # Validate sbu_code format if provided
        sbu_code = data.get('sbu_code')
        if sbu_code:
            if not re.match(r'^SBU-[A-Z0-9]+$', sbu_code):
                raise BusinessValidationError("SBU code must follow format: SBU-XXXX")