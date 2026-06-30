from organization_unit.models import Branch

class BranchSelector:
    @staticmethod
    def list_by_region(region):
        return Branch.objects.filter(region=region, is_active=True)

    @staticmethod
    def get_queryset():
        return Branch.objects.select_related("country", "legal_entity")

    def get_with_filters(self, filters):
        queryset = self.get_queryset()

        if filters.get('branch_code'):
            queryset = queryset.filter(branch_code__icontains=filters['branch_code'])
        if filters.get('branch_name'):
            queryset = queryset.filter(branch_name__icontains=filters['branch_name'])
        if filters.get('region'):
            queryset = queryset.filter(region__icontains=filters['region'])
        if filters.get('zone'):
            queryset = queryset.filter(zone__icontains=filters['zone'])
        if filters.get('is_active') is not None:
            queryset = queryset.filter(is_active=filters['is_active'])
        if filters.get('legal_entity'):
            queryset = queryset.filter(legal_entity_id=filters['legal_entity'])
        if filters.get('country'):
            queryset = queryset.filter(country_id=filters['country'])

        return queryset

    def get_by_id(self, branch_id):
        try:
            return self.get_queryset().get(id=branch_id)
        except Branch.DoesNotExist:
            return None

    def get_active(self):
        return self.get_queryset().filter(is_active=True)

    def get_by_legal_entity(self, legal_entity_id):
        return self.get_queryset().filter(legal_entity_id=legal_entity_id, is_active=True)