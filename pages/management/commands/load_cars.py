import json
from django.core.management.base import BaseCommand
from pages.models import Car
from pathlib import Path

class Command(BaseCommand):
    help = "Load cars from JSON file"

    def handle(self, *args, **kwargs):
        json_path = Path("pages/data/cars.json")

        with open(json_path, "r", encoding="utf-8") as file:
            cars = json.load(file)

        for item in cars:
            Car.objects.get_or_create(
                name=item["name"],
                defaults={
                    "category": item["category"],
                    "description": item["description"],
                    "availability": item["availability"],
                    "image": item["image"],
                }
            )

        self.stdout.write(self.style.SUCCESS("Cars loaded successfully"))
