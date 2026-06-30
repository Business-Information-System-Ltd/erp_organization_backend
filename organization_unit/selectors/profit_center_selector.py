from organization_unit.models import ProfitCenter  # adjust import as needed

class ProfitCenterSelector:
    def get_queryset(self):
        # Base queryset, maybe with select_related/prefetch_related
        return ProfitCenter.objects.all()

    def get_by_id(self, profit_center_id):
        try:
            return ProfitCenter.objects.get(id=profit_center_id)
        except ProfitCenter.DoesNotExist:
            return None

    def get_with_filters(self, filters=None):
        """
        Accepts a dict of filters and returns a filtered queryset.
        """
        queryset = self.get_queryset()
        if filters:
            if isinstance(filters, dict):
                queryset = queryset.filter(**filters)
            else:
                queryset = queryset.filter(filters)
        return queryset