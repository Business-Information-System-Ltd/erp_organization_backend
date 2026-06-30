from organization_unit.models import StorageLocation

class StorageLocationRepository:
    def create(self, data):
        return StorageLocation.objects.create(**data)

    def get_by_warehouse(self, warehouse_id):
        return StorageLocation.objects.filter(warehouse_id=warehouse_id)