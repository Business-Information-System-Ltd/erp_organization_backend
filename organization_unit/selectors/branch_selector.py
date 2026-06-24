from organization_unit.models import Branch

class BranchSelector:
    @staticmethod
    def list_by_region(region):
        return Branch.objects.filter(region=region, is_active=True)

    @staticmethod
    def get_queryset():
        return Branch.objects.select_related("country")