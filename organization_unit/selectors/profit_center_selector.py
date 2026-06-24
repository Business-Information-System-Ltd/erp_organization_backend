from organization_unit.models import ProfitCenter

class ProfitCenterSelector:
    @staticmethod
    def get_queryset():
        return ProfitCenter.objects.select_related("sbu", "branch")

    @staticmethod
    def list_by_branch(branch_id):
        return ProfitCenter.objects.filter(branch_id=branch_id, is_active=True)