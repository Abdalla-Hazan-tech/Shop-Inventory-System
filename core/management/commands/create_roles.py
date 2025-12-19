from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission


class Command(BaseCommand):
    help = 'Create default roles: Admin and Cashier'

    def handle(self, *args, **options):
        admin_group, _ = Group.objects.get_or_create(name='Admin')
        cashier_group, _ = Group.objects.get_or_create(name='Cashier')
        # Admin: assign all permissions (careful in production - review manually)
        perms = Permission.objects.all()
        admin_group.permissions.set(perms)
        # Cashier: give add/change sale permissions
        sale_perms = Permission.objects.filter(codename__icontains='sale')
        cashier_group.permissions.set(sale_perms)
        self.stdout.write(self.style.SUCCESS('Created/updated Admin and Cashier groups'))
