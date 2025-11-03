# Django Article Scraper

System do automatycznego scrapowania artykułów ze stron internetowych z REST API, zbudowany przy użyciu Django, Playwright i wzorca projektowego Template Method.

## 📋 Opis projektu

Aplikacja umożliwia:
- Scrapowanie artykułów z wielu źródeł internetowych (w tym stron z dynamicznym renderowaniem JavaScript)
- Przechowywanie artykułów w bazie PostgreSQL z walidacją duplikatów
- Normalizację dat publikacji do ujednoliconego formatu
- Dostęp do zescrapowanych danych przez REST API z możliwością filtrowania

## 🚀 Technologie

- **Python 3.13**
- **Django 5.1.3** - framework webowy
- **Django REST Framework 3.15.2** - REST API
- **Playwright 1.48.0** - scraping stron z JavaScript
- **PostgreSQL** - baza danych
- **BeautifulSoup4** - parsowanie i czyszczenie HTML
- **dateparser** - parsowanie różnych formatów dat
- **python-dotenv** - zarządzanie zmiennymi środowiskowymi
- **nest-asyncio** - obsługa async event loops

## 🏗️ Architektura

Projekt wykorzystuje **Template Method Pattern** do obsługi różnych źródeł artykułów:
```
articles/scrapers/
├── base_scraper.py           # Klasa abstrakcyjna z algorytmem scrapowania
├── galicjaexpress_scraper.py # Implementacja dla galicjaexpress.pl
├── takegroup_scraper.py      # Implementacja dla take-group.github.io
└── scraper_factory.py        # Factory do wyboru odpowiedniego scrapera
```

**Zalety tego podejścia:**
- Łatwa rozbudowa o nowe źródła
- Wspólna logika (Playwright, czyszczenie HTML, normalizacja dat) w jednym miejscu
- Separacja odpowiedzialności (każdy scraper wie tylko o swojej strukturze HTML)

## 🐳 Quick Start z Docker (Rekomendowane)

Najszybszy sposób uruchomienia projektu - bez instalacji PostgreSQL!

### Wymagania
- Docker Desktop zainstalowany
- Docker Compose (zazwyczaj dołączony do Docker Desktop)

### Uruchomienie
```bash
# Sklonuj repo
git clone https://github.com/Grzechu700/django-article-scraper.git
cd django-article-scraper

# Uruchom wszystko jedną komendą!
docker-compose up --build

# Aplikacja dostępna na: http://localhost:8000
# API: http://localhost:8000/api/articles/
```

### Scraping artykułów (w Docker)
```bash
# W nowym terminalu:
docker-compose exec web python manage.py scrape_articles
```

### Zatrzymanie
```bash
docker-compose down

# Usuń również wolumeny (baza danych):
docker-compose down -v
```

---

## 📦 Instalacja

### 1. Wymagania wstępne

- Python 3.10 lub nowszy
- PostgreSQL 12 lub nowszy
- Git

### 2. Klonowanie repozytorium
```bash
git clone https://github.com/Grzechu700/django-article-scraper.git
cd django-article-scraper
```

### 3. Utworzenie i aktywacja środowiska wirtualnego
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 4. Instalacja zależności
```bash
pip install -r requirements.txt
playwright install
```

**Uwaga:** `playwright install` pobiera przeglądarki (Chromium, Firefox, WebKit) - może zająć kilka minut.

## 🗄️ Konfiguracja bazy danych

### 1. Instalacja PostgreSQL

- **Windows:** [Pobierz instalator](https://www.postgresql.org/download/windows/)
- **Linux:** `sudo apt-get install postgresql`
- **Mac:** `brew install postgresql`

### 2. Utworzenie bazy danych
```sql
CREATE DATABASE article_scraper_db;
CREATE USER scraper_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE article_scraper_db TO scraper_user;
```

### 3. Konfiguracja zmiennych środowiskowych

Utwórz plik `.env` w głównym katalogu projektu:
```env
DB_NAME=article_scraper_db
DB_USER=scraper_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
SECRET_KEY=your-secret-key-here
```

**Uwaga:** Plik `.env` jest w `.gitignore` i nie będzie commitowany do repozytorium.

### 4. Migracje
```bash
python manage.py migrate
```

## 🕷️ Uruchomienie scrapera

### Scraping wszystkich artykułów
```bash
python manage.py scrape_articles
```

**Komenda automatycznie:**
- Scrape'uje 4 artykuły z różnych źródeł
- Sprawdza duplikaty (walidacja po `source_url`)
- Normalizuje daty do formatu `dd.mm.yyyy HH:mm:ss`
- Zapisuje dane do bazy PostgreSQL
- Wyświetla progress messages

**Przykładowy output:**
```
Starting scraping 4 articles...

[1/4] Processing: https://galicjaexpress.pl/...
[SUCCESS] Scraped: https://galicjaexpress.pl/...

[2/4] Processing: https://galicjaexpress.pl/...
[SKIP] Already exists: https://galicjaexpress.pl/...

✅ Scraping completed!
```

### Scraping pojedynczego artykułu
```bash
python scrape_single.py "https://example.com/article"
```

## 🌐 API Endpoints

### Uruchomienie serwera
```bash
python manage.py runserver
```

Serwer będzie dostępny pod adresem: `http://127.0.0.1:8000/`

### Dostępne endpointy

#### 1. Lista wszystkich artykułów
```http
GET /api/articles/
```

**Przykład odpowiedzi:**
```json
{
    "count": 4,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "title": "Ford C-Max jaki silnik benzynowy wybrać...",
            "original_content": "<div>...</div>",
            "plain_text_content": "Ford C-Max...",
            "source_url": "https://galicjaexpress.pl/...",
            "publication_date": "12.10.2025 00:00:00",
            "created_at": "2025-11-02T14:30:00Z",
            "updated_at": "2025-11-02T14:30:00Z"
        }
    ]
}
```

#### 2. Szczegóły pojedynczego artykułu
```http
GET /api/articles/{id}/
```

**Przykład:**
```bash
curl http://127.0.0.1:8000/api/articles/1/
```

#### 3. Filtrowanie po źródłowej domenie
```http
GET /api/articles/?source={domain}
```

**Przykłady:**
```bash
# Tylko artykuły z galicjaexpress.pl
curl http://127.0.0.1:8000/api/articles/?source=galicjaexpress.pl

# Tylko artykuły z take-group.github.io
curl http://127.0.0.1:8000/api/articles/?source=take-group.github.io
```

**Paginacja:** API automatycznie paginuje wyniki (10 artykułów na stronę).

## 📁 Struktura projektu
```
django-article-scraper/
├── articles/                   # Główna aplikacja Django
│   ├── models.py              # Model Article
│   ├── serializers.py         # DRF serializer
│   ├── views.py               # API ViewSet
│   ├── urls.py                # Routing API
│   ├── scrapers/              # Moduł scraperów
│   │   ├── base_scraper.py    # Klasa abstrakcyjna (Template Method)
│   │   ├── galicjaexpress_scraper.py
│   │   ├── takegroup_scraper.py
│   │   └── scraper_factory.py
│   └── management/
│       └── commands/
│           └── scrape_articles.py  # Django management command
├── config/                    # Konfiguracja Django
│   ├── settings.py
│   └── urls.py
├── scrape_single.py          # Standalone scraper (subprocess)
├── requirements.txt          # Zależności
├── .env                      # Zmienne środowiskowe (nie w repo)
├── .gitignore
└── README.md
```

## 🔍 Kluczowe funkcjonalności

### 1. Parser dat z obsługą wielu formatów

System automatycznie parsuje i normalizuje różne formaty dat:

- `"2 days ago"` → `02.11.2025 00:00:00`
- `"October 14, 2024"` → `14.10.2024 00:00:00`
- `"2024-10-14"` → `14.10.2024 00:00:00`
- `"yesterday"` → odpowiednia data z `00:00:00`

Wykorzystuje bibliotekę `dateparser` z konfiguracją timezone (UTC) dla spójności.

### 2. Walidacja duplikatów

Przed zapisem artykułu, system sprawdza czy dany `source_url` już istnieje w bazie:
- Jeśli TAK → pomija scraping (komunikat `[SKIP]`)
- Jeśli NIE → scrape'uje i zapisuje

### 3. Izolacja procesów

Każdy artykuł jest scrapowany w **osobnym procesie Pythona** (subprocess), co zapewnia:
- Pełną izolację event loops (rozwiązanie problemów async)
- Stabilność - błąd w jednym nie wpływa na inne
- Możliwość równoległego wykonania (potencjalna optymalizacja)

### 4. Obsługa błędów

System gracefully obsługuje:
- Timeout stron (60s per strona)
- Brak elementów na stronie
- Niepoprawne formaty dat (fallback: `01.01.2000 00:00:00`)
- Błędy sieci
- Nieoczekiwane wyjątki

Każdy błąd jest logowany z kontekstem.

## 📊 Założenia i ograniczenia

### Założenia

1. **Struktura HTML jest stabilna** - scrapers używają selektorów CSS specyficznych dla aktualnej struktury stron
2. **Daty są dostępne** - jeśli strona nie podaje daty, używany jest fallback
3. **PostgreSQL jest dostępny** - projekt wymaga działającej instancji PostgreSQL

### Ograniczenia

1. **Scraping sekwencyjny** - artykuły są scrapowane jeden po drugim (można zoptymalizować przez async/parallel)
2. **Timeout 60s** - bardzo wolne strony mogą przekroczyć timeout
3. **Tylko GET operations** - API jest read-only (zgodnie z wymaganiami)
4. **Brak autentykacji** - API jest publiczne (można dodać DRF authentication)

### Znane problemy

- **galicjaexpress.pl** - strony czasem wolno się ładują, co może prowadzić do timeoutów
  - **Rozwiązanie:** Zwiększyć timeout lub retry logic
- **Windows console encoding** - emoji mogą nie wyświetlać się poprawnie
  - **Rozwiązanie:** Używamy zwykłego tekstu w nawiasach `[SUCCESS]`

## 🧪 Testowanie

### Test management command
```bash
python manage.py scrape_articles
```

### Test API
```bash
# Uruchom serwer
python manage.py runserver

# W drugim terminalu testuj endpointy
curl http://127.0.0.1:8000/api/articles/
curl http://127.0.0.1:8000/api/articles/1/
curl http://127.0.0.1:8000/api/articles/?source=galicjaexpress.pl
```

### Sprawdzenie bazy danych
```bash
python manage.py shell
```
```python
from articles.models import Article
print(f"Total articles: {Article.objects.count()}")
for article in Article.objects.all():
    print(f"- {article.title} | {article.publication_date}")
```

## 🚀 Potencjalne rozszerzenia

- **Async scraping** - równoległe scrapowanie dla szybkości
- **Celery tasks** - okresowe automatyczne scraping
- **Admin panel** - zarządzanie artykułami przez Django Admin
- **Testy jednostkowe** - pytest + fixtures
- **Docker** - konteneryzacja aplikacji + PostgreSQL
- **API authentication** - DRF Token/JWT authentication
- **Webhook notifications** - powiadomienia o nowych artykułach
- **Full-text search** - PostgreSQL full-text search lub Elasticsearch

## 👨‍💻 Autor

Projekt stworzony jako zadanie rekrutacyjne dla **TakeGroup**.

## 📄 Licencja

Projekt edukacyjny - brak licencji.