from organization_unit.models import Department

class DepartmentSelector:
    def get_queryset(self):
        return Department.objects.select_related("branch").all()

    def get_by_id(self, department_id):
        try:
            return Department.objects.select_related("branch").get(id=department_id)
        except Department.DoesNotExist:
            return None

    def get_with_filters(self, filters):
        # အခြေခံ queryset ကိုယူပါ
        queryset = self.get_queryset()
        
        # filters ရှိရင် စစ်ထုတ်ပါ
        if filters:
            if isinstance(filters, dict):
                queryset = queryset.filter(**filters)
            else:
                queryset = queryset.filter(filters)
        
        return queryset