from django.db import transaction
from organization_unit.repositories.facility_repository import FacilityRepository

class FacilityApplicationService:
    def __init__(self):
        self.repo = FacilityRepository()

    def create(self, user, data):
        # Remove user if not needed
        with transaction.atomic():
            return self.repo.create(data)

    def update(self, user, f_id, data):
        with transaction.atomic():
            instance = self.repo.get_by_id(f_id)
            return self.repo.update(instance, data)

    def delete(self, user, f_id):
        with transaction.atomic():
            return self.repo.delete(f_id)