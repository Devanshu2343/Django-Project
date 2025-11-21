from django.core.management.base import BaseCommand
from properties.models import PropertyType


class Command(BaseCommand):
    help = 'Creates default property types'

    def handle(self, *args, **options):
        property_types = [
            {'name': 'Apartment', 'description': 'Apartment unit'},
            {'name': 'House', 'description': 'Single family house'},
            {'name': 'Villa', 'description': 'Luxury villa'},
            {'name': 'Condo', 'description': 'Condominium'},
            {'name': 'Townhouse', 'description': 'Townhouse'},
            {'name': 'Studio', 'description': 'Studio apartment'},
        ]
        
        created_count = 0
        for pt_data in property_types:
            pt, created = PropertyType.objects.get_or_create(
                name=pt_data['name'],
                defaults={'description': pt_data['description']}
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Created property type: {pt.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Property type already exists: {pt.name}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'\nSuccessfully processed {len(property_types)} property types. {created_count} new types created.')
        )

