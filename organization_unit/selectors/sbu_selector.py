from organization_unit.models import SBU

class SBUSelector:
    @staticmethod
    def get_queryset():
        return SBU.objects.all()

    def get_with_filters(self, filters):
        queryset = self.get_queryset()

        # ❌ မှားနေတဲ့ line ကို ပြင်ပါ
        # query = SBU.objects.filter(is_deleted=False)   # ← ဒီဟာကို ဖျက်ပါ

        if filters.get('sbu_code'):
            queryset = queryset.filter(sbu_code__icontains=filters['sbu_code'])
        if filters.get('sbu_name'):
            queryset = queryset.filter(sbu_name__icontains=filters['sbu_name'])
        if filters.get('sbu_type'):
            queryset = queryset.filter(sbu_type=filters['sbu_type'])
        if filters.get('is_active') is not None:
            queryset = queryset.filter(is_active=filters['is_active'])

        return queryset

    def get_by_id(self, sbu_id):
        try:
            return self.get_queryset().get(id=sbu_id)
        except SBU.DoesNotExist:
            return None

    def get_active(self):
        return self.get_queryset().filter(is_active=True)

    def get_by_type(self, sbu_type):
        return self.get_queryset().filter(sbu_type=sbu_type, is_active=True)