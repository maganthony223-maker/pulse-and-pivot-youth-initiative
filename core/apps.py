from django.apps import AppConfig
from django.db.models.signals import post_migrate

def create_roles(sender, **kwargs):
    from django.contrib.auth.models import Group, Permission
    roles = {
        "Content Editor": ["program", "galleryimage", "teammember", "contactmessage"],
        "Site Manager": ["program", "galleryimage", "teammember", "contactmessage", "sitesettings"],
    }
    for name, models in roles.items():
        group, _ = Group.objects.get_or_create(name=name)
        perms = Permission.objects.filter(content_type__app_label="core", content_type__model__in=models)
        if name == "Content Editor":
            perms = perms.exclude(codename__startswith="delete_contactmessage")
        group.permissions.set(perms)

class CoreConfig(AppConfig):
    name = "core"
    def ready(self):
        post_migrate.connect(create_roles, sender=self)
