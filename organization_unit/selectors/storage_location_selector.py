from organization_unit.models import StorageLocation

class StorageLocationSelector:
    @staticmethod
    def get_queryset():
        return StorageLocation.objects.select_related('warehouse').all()

    def get_all(self):
        return self.get_queryset()

    def get_with_filters(self, filters):
        queryset = self.get_queryset()
        # Add filter logic here if needed
        return queryset

    def get_by_id(self, storage_location_id):
        try:
            return self.get_queryset().get(id=storage_location_id)
        except StorageLocation.DoesNotExist:
            return None