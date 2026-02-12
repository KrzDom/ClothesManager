from django.core.management.base import BaseCommand, CommandError
from frontend import models

from frontend.models import Item



class Command(BaseCommand):
    help = "Alter existing database entry using id and date (MM-YYYY)"

    def add_arguments(self, parser):
        parser.add_argument(
            "id",
            type=int,
            help="ID of the object to alter"
        )

        parser.add_argument(
            "wears",
            type=int,
            help="Number of wears "
        )

    
    def handle(self, *args, **options):
        item_id = options["id"]
        item_wears = options["wears"]

        try:
            item = models.Item.objects.get(pk=item_id)
        except models.Item.DoesNotExist:
            raise CommandError("Kleidungsstück nicht vorhanden")

        wears = [
            models.Wear(item=item)
            for _ in range(item_wears)
        ]

        models.Wear.objects.bulk_create(wears)

        self.stdout.write(
            self.style.SUCCESS(f"{item_wears} Wears für Item {item_id} erstellt")
        )


