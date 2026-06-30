from organization_unit.models import Facility

class FacilitySelector:
    @staticmethod
    def get_queryset():
        return Facility.objects.select_related('branch', 'legal_entity').all()

    def get_with_filters(self, filters):
        queryset = self.get_queryset()

        if filters.get('facility_code'):
            queryset = queryset.filter(facility_code__icontains=filters['facility_code'])
        if filters.get('facility_name'):
            queryset = queryset.filter(facility_name__icontains=filters['facility_name'])
        if filters.get('facility_type'):
            queryset = queryset.filter(facility_type__icontains=filters['facility_type'])
        if filters.get('branch'):
            queryset = queryset.filter(branch_id=filters['branch'])
        if filters.get('legal_entity'):
            queryset = queryset.filter(legal_entity_id=filters['legal_entity'])
        if filters.get('is_inventory') is not None:
            queryset = queryset.filter(is_inventory=filters['is_inventory'])
        if filters.get('is_active') is not None:
            queryset = queryset.filter(is_active=filters['is_active'])

        return queryset

    def get_by_id(self, facility_id):
        try:
            return self.get_queryset().get(id=facility_id)
        except Facility.DoesNotExist:
            return None

    def get_active(self):
        return self.get_queryset().filter(is_active=True)

    def get_by_branch(self, branch_id):
        return self.get_queryset().filter(branch_id=branch_id, is_active=True)

    def get_by_legal_entity(self, legal_entity_id):
        return self.get_queryset().filter(legal_entity_id=legal_entity_id, is_active=True)