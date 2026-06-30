from organization_unit.models import CostCenter

class CostCenterSelector:
    @staticmethod
    def get_queryset():
        # Use only fields that actually exist in the CostCenter model
        return CostCenter.objects.select_related('branch', 'legal_entity', 'parent_cost_center').all()

    def get_with_filters(self, filters):
        queryset = self.get_queryset()

        if filters.get('cost_center_code'):
            queryset = queryset.filter(cost_center_code__icontains=filters['cost_center_code'])
        if filters.get('cost_center_name'):
            queryset = queryset.filter(cost_center_name__icontains=filters['cost_center_name'])
        if filters.get('branch'):
            queryset = queryset.filter(branch_id=filters['branch'])
        if filters.get('legal_entity'):
            queryset = queryset.filter(legal_entity_id=filters['legal_entity'])
        if filters.get('manager'):
            queryset = queryset.filter(manager__icontains=filters['manager'])
        if filters.get('responsible_unit'):
            queryset = queryset.filter(responsible_unit__icontains=filters['responsible_unit'])
        if filters.get('is_active') is not None:
            queryset = queryset.filter(is_active=filters['is_active'])

        return queryset

    def get_by_id(self, cost_center_id):
        try:
            return self.get_queryset().get(id=cost_center_id)
        except CostCenter.DoesNotExist:
            return None

    def get_active(self):
        return self.get_queryset().filter(is_active=True)

    def get_by_branch(self, branch_id):
        return self.get_queryset().filter(branch_id=branch_id, is_active=True)

    def get_by_legal_entity(self, legal_entity_id):
        return self.get_queryset().filter(legal_entity_id=legal_entity_id, is_active=True)