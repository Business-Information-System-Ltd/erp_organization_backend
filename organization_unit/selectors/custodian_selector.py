from organization_unit.models import Custodian

class CustodianSelector:
    @staticmethod
    def get_queryset():
        return Custodian.objects.select_related('branch', 'legal_entity').all()

    def get_all(self):
        return self.get_queryset()

    def get_with_filters(self, filters):
        queryset = self.get_queryset()
        # Add filter logic here if needed
        return queryset

    def get_by_id(self, custodian_id):
        try:
            return self.get_queryset().get(id=custodian_id)
        except Custodian.DoesNotExist:
            return None