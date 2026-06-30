from organization_unit.models import ProjectStructure

class ProjectStructureSelector:
    @staticmethod
    def get_queryset():
        return ProjectStructure.objects.all()

    def get_all(self):
        return self.get_queryset()

    def get_with_filters(self, filters):
        queryset = self.get_queryset()
        # Add filter logic here if needed
        return queryset

    def get_by_id(self, project_structure_id):
        try:
            return self.get_queryset().get(id=project_structure_id)
        except ProjectStructure.DoesNotExist:
            return None