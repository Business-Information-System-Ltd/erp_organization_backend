from organization_unit.models import ProjectStructure

class ProjectStructureRepository:
    def create(self, data):
        return ProjectStructure.objects.create(**data)

    def get_active_projects(self):
        return ProjectStructure.objects.filter(status='Active')