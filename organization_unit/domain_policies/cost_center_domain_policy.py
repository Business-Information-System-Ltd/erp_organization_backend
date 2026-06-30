from organization_unit.common.exceptions.exceptions import BusinessValidationError
import re

class CostCenterDomainPolicy:
    def validate_create(self, data):
        """
        Validate cost center creation data.
        """
        # Required fields
        if not data.get('cost_center_code'):
            raise BusinessValidationError("Cost center code is required")
        if not data.get('cost_center_name'):
            raise BusinessValidationError("Cost center name is required")
        if not data.get('branch'):
            raise BusinessValidationError("Branch is required")
        if not data.get('responsible_unit'):
            raise BusinessValidationError("Responsible unit is required")
        
        # Validate cost_center_code format (CC-XXXX)
        cost_center_code = data.get('cost_center_code')
        if cost_center_code:
            if not re.match(r'^CC-\d{4}$', cost_center_code):
                raise BusinessValidationError("Cost center code must be in format: CC-XXXX")
        
        # Validate cost_center_name length
        cost_center_name = data.get('cost_center_name')
        if cost_center_name and len(cost_center_name) < 2:
            raise BusinessValidationError("Cost center name must be at least 2 characters")
        if cost_center_name and len(cost_center_name) > 100:
            raise BusinessValidationError("Cost center name must not exceed 100 characters")
        
        # Validate responsible_unit
        responsible_unit = data.get('responsible_unit')
        if responsible_unit and len(responsible_unit) < 2:
            raise BusinessValidationError("Responsible unit must be at least 2 characters")
        
        # Validate manager
        if not data.get('manager'):
            raise BusinessValidationError("Manager is required")
        
        # At least one of branch or legal_entity
        if not data.get('branch') and not data.get('legal_entity'):
            raise BusinessValidationError("At least one of Branch or Legal Entity is required")
    
    def validate_update(self, data):
        """
        Validate cost center update data.
        """
        if 'cost_center_code' in data and not data['cost_center_code']:
            raise BusinessValidationError("Cost center code cannot be empty")
        if 'cost_center_name' in data and not data['cost_center_name']:
            raise BusinessValidationError("Cost center name cannot be empty")
        if 'branch' in data and not data['branch']:
            raise BusinessValidationError("Branch is required")
        if 'responsible_unit' in data and not data['responsible_unit']:
            raise BusinessValidationError("Responsible unit is required")
        if 'manager' in data and not data['manager']:
            raise BusinessValidationError("Manager is required")
        
        # Validate cost_center_code format if provided
        cost_center_code = data.get('cost_center_code')
        if cost_center_code:
            if not re.match(r'^CC-\d{4}$', cost_center_code):
                raise BusinessValidationError("Cost center code must be in format: CC-XXXX")