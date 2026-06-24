from organization_unit.models import OrganizationUnit


class OrganizationUnitSelector:

    @staticmethod
    def get_by_id(unit_id):
        return OrganizationUnit.objects.get(id=unit_id)

    @staticmethod
    def get_by_code(unit_code):
        return OrganizationUnit.objects.get(
            unit_code=unit_code
        )

    @staticmethod
    def get_active_by_code(unit_code):
        return OrganizationUnit.objects.get(
            unit_code=unit_code,
            is_active=True
        )

    @staticmethod
    def list_active():
        return OrganizationUnit.objects.filter(
            is_active=True
        )

    @staticmethod
    def list_by_type(unit_type):
        return OrganizationUnit.objects.filter(
            unit_type=unit_type,
            is_active=True
        )

    @staticmethod
    def get_children(parent_id):
        return OrganizationUnit.objects.filter(
            parent_unit_id=parent_id,
            is_active=True
        )
    
    @staticmethod
    def get_queryset():
        return OrganizationUnit.objects.select_related(
            "legal_entity",
            "parent_unit"
        )