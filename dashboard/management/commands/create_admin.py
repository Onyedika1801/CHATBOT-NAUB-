import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the initial admin account from environment variables if it does not exist."

    def handle(self, *args, **options):
        User = get_user_model()

        username = os.environ.get("ADMIN_USERNAME")
        email = os.environ.get("ADMIN_EMAIL", "")
        password = os.environ.get("ADMIN_PASSWORD")

        if not username or not password:
            self.stdout.write(
                self.style.WARNING(
                    "ADMIN_USERNAME and/or ADMIN_PASSWORD is not set; skipping admin creation."
                )
            )
            return

        user = User.objects.filter(username__iexact=username).first()

        if user:
            self.stdout.write(
                self.style.SUCCESS(
                    f"Admin user '{user.username}' already exists; no new account created."
                )
            )
            return

        user = User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Initial admin user '{user.username}' created successfully."
            )
        )
