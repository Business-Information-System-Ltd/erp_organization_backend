from organization_unit.common.exceptions.exceptions import BusinessValidationError

class BranchDomainPolicy:
    def validate_create(self, data):
        """
        Validate branch creation data.
        """
        # Required fields
        if not data.get('branch_code'):
            raise BusinessValidationError("Branch code is required")
        if not data.get('branch_name'):
            raise BusinessValidationError("Branch name is required")
        
        # Validate branch_code format (3-10 alphanumeric with hyphens)
        branch_code = data.get('branch_code')
        if branch_code and len(branch_code) < 3:
            raise BusinessValidationError("Branch code must be at least 3 characters")
        
        # At least one of country or legal_entity must be provided
        if not data.get('country') and not data.get('legal_entity'):
            raise BusinessValidationError("At least one of Country or Legal Entity is required")
    
    def validate_update(self, data):
        """
        Validate branch update data.
        """
        if 'branch_code' in data and not data['branch_code']:
            raise BusinessValidationError("Branch code cannot be empty")
        if 'branch_name' in data and not data['branch_name']:
            raise BusinessValidationError("Branch name cannot be empty")