"""Validate content/<slug>/<key>/resources.md (curated articles and videos) and print a summary.

Exit code 1 if the file is missing or has problems, so Claude Code can loop until it prints OK.
"""

from django.core.management.base import BaseCommand, CommandError

from apps.content import repository
from apps.content.mdformat.model import RESOURCE_SECTIONS
from apps.materials import services


class Command(BaseCommand):
    help = "Validate content/<slug>/<key>/resources.md written by the find-articles skill."

    def add_arguments(self, parser):
        parser.add_argument("slug")
        parser.add_argument("key")

    def handle(self, *args, slug, key, **opts):
        services.get_chapter(slug, key)
        loaded = repository.load(slug, key, "resources")
        if not loaded.exists:
            raise CommandError(f"{loaded.path} does not exist")
        for issue in loaded.issues:
            self.stdout.write(str(issue))
        if loaded.doc:
            counts = " · ".join(f"{len(loaded.doc.sections[k])} {v[0].lower()}" for k, v in RESOURCE_SECTIONS.items())
            self.stdout.write(counts)
        if loaded.issues:
            raise CommandError(f"{len(loaded.issues)} problem(s) in resources.md")
        self.stdout.write(self.style.SUCCESS("OK"))
