# from organization_unit.models import SBU

# class SBUSelector:
#     @staticmethod
#     def list_by_type(sbu_type):
#         return SBU.objects.filter(sbu_type=sbu_type, is_active=True)
# organization_unit/selectors/sbu_selector.py
from organization_unit.models import SBU

class SBUSelector:
    @staticmethod
    def get_queryset():
        """Return all SBUs"""
        return SBU.objects.all()

    @staticmethod
    def list_by_type(sbu_type):
        """Filter SBUs by type"""
        queryset = SBU.objects.all()
        if sbu_type:
            queryset = queryset.filter(sbu_type=sbu_type)
        return queryset

    @staticmethod
    def get_by_id(sbu_id):
        """Get single SBU by ID"""
        try:
            return SBU.objects.get(id=sbu_id)
        except SBU.DoesNotExist:
            return None