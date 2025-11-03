from django.core.management.base import BaseCommand
import subprocess
import sys
import shlex


class Command(BaseCommand):
    help = "Scrapes articles from specified URLs"

    def handle(self, *args, **options):
        urls = [
            "https://galicjaexpress.pl/ford-c-max-jaki-silnik-benzynowy-wybrac-aby-zaoszczedzic-na-paliwie",
            "https://galicjaexpress.pl/bmw-e9-30-cs-szczegolowe-informacje-o-osiagach-i-historii-modelu",
            "https://take-group.github.io/example-blog-without-ssr/jak-kroic-piers-z-kurczaka-aby-uniknac-suchych-kawalkow-miesa",
            "https://take-group.github.io/example-blog-without-ssr/co-mozna-zrobic-ze-schabu-oprocz-kotletow-5-zaskakujacych-przepisow"
        ]

        self.stdout.write(f"\nStarting scraping {len(urls)} articles...\n")

        for i, url in enumerate(urls, start=1):
            self.stdout.write(f"\n[{i}/{len(urls)}] Processing: {url}")

            try:
                result = subprocess.run(
                    [sys.executable, 'scrape_single.py', shlex.quote(url)],
                    capture_output=True,
                    text=True,
                    timeout=120  # 2 minutes max per article
                )

                if result.stdout:
                    self.stdout.write(result.stdout.strip())
                if result.stderr:
                    self.stdout.write(self.style.ERROR(result.stderr.strip()))

            except subprocess.TimeoutExpired:
                self.stdout.write(self.style.ERROR('❌ Timeout (120s exceeded)'))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f'❌ Error: {str(e)}'))

        self.stdout.write(self.style.SUCCESS('\n✅ Scraping completed!'))
