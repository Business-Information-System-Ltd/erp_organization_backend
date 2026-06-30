from organization_unit.models import Custodian

class CustodianRepository:
    def create(self, data):
        return Custodian.objects.create(**data)

    def get_by_id(self, custodian_id):
        return Custodian.objects.filter(custodian_id=custodian_id).first()