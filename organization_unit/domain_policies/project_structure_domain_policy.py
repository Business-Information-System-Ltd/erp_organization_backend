from organization_unit.common.exceptions.exceptions import BusinessValidationError
import re

class ProjectStructurePolicy:
    def validate_create(self, data):
        """
        Validate project structure creation data.
        """
        # Required fields
        if not data.get('project_code'):
            raise BusinessValidationError("Project code is required")
        if not data.get('project_name'):
            raise BusinessValidationError("Project name is required")
        if not data.get('project_type'):
            raise BusinessValidationError("Project type is required")
        if not data.get('project_manager'):
            raise BusinessValidationError("Project manager is required")
        if not data.get('start_date'):
            raise BusinessValidationError("Start date is required")
        
        # Validate project_code format (PRJ-XXXX)
        project_code = data.get('project_code')
        if project_code:
            if not project_code.startswith("PRJ-"):
                raise BusinessValidationError("Project code must start with 'PRJ-'")
        
        # Validate project_name length
        project_name = data.get('project_name')
        if project_name and len(project_name) < 2:
            raise BusinessValidationError("Project name must be at least 2 characters")
        if project_name and len(project_name) > 100:
            raise BusinessValidationError("Project name must not exceed 100 characters")
        
        # Validate status if provided
        status = data.get('status')
        if status:
            valid_statuses = ['Active', 'Inactive', 'Planned', 'On Hold', 'Completed', 'Cancelled']
            if status not in valid_statuses:
                raise BusinessValidationError(f"Status must be one of: {', '.join(valid_statuses)}")
        
        # Validate dates
        start_date = data.get('start_date')
        end_date = data.get('end_date')
        if start_date and end_date and end_date < start_date:
            raise BusinessValidationError("End date cannot be before start date")
    
    def validate_update(self, data):
        """
        Validate project structure update data.
        """
        if 'project_code' in data and not data['project_code']:
            raise BusinessValidationError("Project code cannot be empty")
        if 'project_name' in data and not data['project_name']:
            raise BusinessValidationError("Project name cannot be empty")
        if 'project_type' in data and not data['project_type']:
            raise BusinessValidationError("Project type cannot be empty")
        
        # Validate project_code format if provided
        project_code = data.get('project_code')
        if project_code:
            if not project_code.startswith("PRJ-"):
                raise BusinessValidationError("Project code must start with 'PRJ-'")
        
        # Validate status if provided
        status = data.get('status')
        if status:
            valid_statuses = ['Active', 'Inactive', 'Planned', 'On Hold', 'Completed', 'Cancelled']
            if status not in valid_statuses:
                raise BusinessValidationError(f"Status must be one of: {', '.join(valid_statuses)}")
        
        # Validate dates if provided
        start_date = data.get('start_date')
        end_date = data.get('end_date')
        if start_date and end_date and end_date < start_date:
            raise BusinessValidationError("End date cannot be before start date")