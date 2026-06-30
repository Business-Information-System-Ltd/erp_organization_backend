from organization_unit.models import Warehouse

class WarehouseSelector:
    @staticmethod
    def get_queryset():
        return Warehouse.objects.select_related('branch', 'legal_entity').all()

    def get_all(self):
        return self.get_queryset()

    def get_with_filters(self, filters):
        queryset = self.get_queryset()

        if filters.get('warehouse_code'):
            queryset = queryset.filter(warehouse_code__icontains=filters['warehouse_code'])
        if filters.get('warehouse_name'):
            queryset = queryset.filter(warehouse_name__icontains=filters['warehouse_name'])
        if filters.get('warehouse_type'):
            queryset = queryset.filter(warehouse_type=filters['warehouse_type'])
        if filters.get('branch'):
            queryset = queryset.filter(branch_id=filters['branch'])
        if filters.get('legal_entity'):
            queryset = queryset.filter(legal_entity_id=filters['legal_entity'])
        if filters.get('is_active') is not None:
            queryset = queryset.filter(is_active=filters['is_active'])

        return queryset

    def get_by_id(self, warehouse_id):
        try:
            return self.get_queryset().get(id=warehouse_id)
        except Warehouse.DoesNotExist:
            return None

    def get_active(self):
        return self.get_queryset().filter(is_active=True)