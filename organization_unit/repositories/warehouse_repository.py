from organization_unit.models import Warehouse

class WarehouseRepository:
    def create(self, data):
        return Warehouse.objects.create(**data)

    def get_all(self):
        return Warehouse.objects.all()