from organization_unit.common.exceptions.exceptions import BusinessValidationError
import re

class ProfitCenterDomainPolicy:
    def validate_create(self, data):
        """
        Validate profit center creation data.
        """
        # Required fields
        if not data.get('profit_center_code'):
            raise BusinessValidationError("Profit center code is required")
        if not data.get('profit_center_name'):
            raise BusinessValidationError("Profit center name is required")
        if not data.get('sbu'):
            raise BusinessValidationError("SBU is required")
        if not data.get('branch'):
            raise BusinessValidationError("Branch is required")
        
        # Validate profit_center_code format
        profit_center_code = data.get('profit_center_code')
        if profit_center_code:
            if not re.match(r'^PC-\d{4}$', profit_center_code):
                raise BusinessValidationError("Profit center code must be in format: PC-XXXX")
        
        # Validate profit_center_name length
        profit_center_name = data.get('profit_center_name')
        if profit_center_name and len(profit_center_name) < 2:
            raise BusinessValidationError("Profit center name must be at least 2 characters")
    
    def validate_update(self, data):
        """
        Validate profit center update data.
        """
        if 'profit_center_code' in data and not data['profit_center_code']:
            raise BusinessValidationError("Profit center code cannot be empty")
        if 'profit_center_name' in data and not data['profit_center_name']:
            raise BusinessValidationError("Profit center name cannot be empty")
        
        # Validate profit_center_code format if provided
        profit_center_code = data.get('profit_center_code')
        if profit_center_code:
            if not re.match(r'^PC-\d{4}$', profit_center_code):
                raise BusinessValidationError("Profit center code must be in format: PC-XXXX")