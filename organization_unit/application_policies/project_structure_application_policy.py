from organization_unit.common.exceptions.exceptions import BusinessValidationError

class ProjectStructureApplicationPolicy:
    def validate_can_create(self, user):
        """
        Check if user can create project structure.
        """
        if not user or user.is_anonymous:
            raise BusinessValidationError("Authentication required to create project")
        # Optionally check permissions
        # if not user.has_perm('organization_unit.add_projectstructure'):
        #     raise BusinessValidationError("You don't have permission to create project")
    
    def validate_can_update(self, user):
        """
        Check if user can update project structure.
        """
        if not user or user.is_anonymous:
            raise BusinessValidationError("Authentication required to update project")
    
    def validate_can_delete(self, user):
        """
        Check if user can delete project structure.
        """
        if not user or user.is_anonymous:
            raise BusinessValidationError("Authentication required to delete project")
    
    def validate_can_view(self, user):
        """
        Check if user can view project structure.
        """
        if not user or user.is_anonymous:
            raise BusinessValidationError("Authentication required to view project")