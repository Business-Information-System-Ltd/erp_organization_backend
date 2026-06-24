from organization_unit.models import Country

class CountrySelector:
    @staticmethod
    def list_active():
        return Country.objects.filter(is_active=True)

    @staticmethod
    def get_by_code(code):
        return Country.objects.filter(country_code=code).first()