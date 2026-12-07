from datetime import date

from django.core.management.base import BaseCommand
from django.db import transaction

from portfolio import seed_data
from portfolio.models import Experience, Profile, Project, Skill


def _parse_dates(item, *fields):
    """Return a copy of `item` with ISO date strings converted to date objects."""
    item = dict(item)
    for field in fields:
        if item.get(field):
            item[field] = date.fromisoformat(item[field])
    return item


class Command(BaseCommand):
    help = (
        'Seed the portfolio with its content. Idempotent: rows are matched by '
        'natural key (title / name / role+company), so running it twice never '
        'duplicates anything and never overwrites edits made in the dashboard '
        'unless --force is given.'
    )

    def add_arguments(self, parser):
        parser.add_argument(
            '--if-empty',
            action='store_true',
            help='Do nothing unless every content table is empty '
                 '(safe to run on every deploy).',
        )
        parser.add_argument(
            '--force',
            action='store_true',
            help='Overwrite existing rows that match a seed row with the seed values.',
        )

    def handle(self, *args, **options):
        if options['if_empty'] and any(
            model.objects.exists()
            for model in (Profile, Project, Skill, Experience)
        ):
            self.stdout.write('Content already present - nothing to seed.')
            return

        force = options['force']
        created = updated = 0

        def upsert(model, lookup, values):
            """Create the row if missing; with --force also refresh an existing one."""
            nonlocal created, updated
            obj, was_created = model.objects.get_or_create(**lookup, defaults=values)
            if was_created:
                created += 1
            elif force:
                for field, value in values.items():
                    setattr(obj, field, value)
                obj.save()
                updated += 1

        with transaction.atomic():
            # Profile is a singleton - never create a second one.
            profile = Profile.objects.first()
            if profile is None:
                Profile.objects.create(**seed_data.PROFILE)
                created += 1
            elif force:
                for field, value in seed_data.PROFILE.items():
                    setattr(profile, field, value)
                profile.save()
                updated += 1

            for item in seed_data.PROJECTS:
                item = _parse_dates(item, 'date_built')
                upsert(Project, {'title': item['title']}, {
                    k: v for k, v in item.items() if k != 'title'})

            for item in seed_data.SKILLS:
                upsert(Skill, {'name': item['name']}, {
                    k: v for k, v in item.items() if k != 'name'})

            for item in seed_data.EXPERIENCE:
                item = _parse_dates(item, 'start_date', 'end_date')
                upsert(
                    Experience,
                    {'role': item['role'], 'company': item['company']},
                    {k: v for k, v in item.items() if k not in ('role', 'company')},
                )

        self.stdout.write(self.style.SUCCESS(
            f'Seed complete: {created} created, {updated} updated.'))
