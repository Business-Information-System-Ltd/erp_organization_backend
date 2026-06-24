from organization_unit.models import LegalEntityProfile
from organization_unit.common.exceptions.exceptions import NotFoundError


class LegalEntityRepository:

    def create(self, data):
        return LegalEntityProfile.objects.create(**data)

    def get_by_id(self, entity_id):
        try:
            return LegalEntityProfile.objects.get(id=entity_id)
        except LegalEntityProfile.DoesNotExist:
            raise NotFoundError("Legal Entity not found")

    def get_by_id_for_update(self, entity_id):
        try:
            return LegalEntityProfile.objects.select_for_update().get(id=entity_id)
        except LegalEntityProfile.DoesNotExist:
            raise NotFoundError("Legal Entity not found")

    def exists_by_code(self, code, exclude_id=None):
        qs = LegalEntityProfile.objects.filter(legal_entity_code=code)
        if exclude_id:
            qs = qs.exclude(id=exclude_id)
        return qs.exists()

    def update(self, instance, data):
        for field, value in data.items():
            setattr(instance, field, value)

        instance.save()
        return instance