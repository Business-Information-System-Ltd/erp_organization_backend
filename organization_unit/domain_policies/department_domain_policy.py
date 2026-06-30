from organization_unit.common.exceptions.exceptions import BusinessValidationError

class DepartmentDomainPolicy:
    def validate_create(self, data):
        """
        Validate department creation data.
        """
        # Required fields
        if not data.get('dept_code'):
            raise BusinessValidationError("Department code is required")
        if not data.get('dept_name'):
            raise BusinessValidationError("Department name is required")
        if not data.get('branch'):
            raise BusinessValidationError("Branch is required")
        
        # Optional: Validate dept_code format
        if data.get('dept_code') and len(data['dept_code']) < 2:
            raise BusinessValidationError("Department code must be at least 2 characters")
    
    def validate_update(self, data):
        """
        Validate department update data.
        """
        if 'dept_code' in data and not data['dept_code']:
            raise BusinessValidationError("Department code cannot be empty")
        if 'dept_name' in data and not data['dept_name']:
            raise BusinessValidationError("Department name cannot be empty")