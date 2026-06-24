from organization_unit.models import CostCenter

class CostCenterSelector:
    @staticmethod
    def get_queryset():
        return CostCenter.objects.select_related("branch", "parent_cost_center")

    @staticmethod
    def list_top_level():
        return CostCenter.objects.filter(parent_cost_center__isnull=True, is_active=True)