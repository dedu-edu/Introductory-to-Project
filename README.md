# Python Монгол лавлах v2 — Next.js + Django + PostgreSQL

Python-ийн суурь 12 сэдвийг (тоо, нөхцөл, давталт, `str`, `list`, `dict`, `set`/`tuple`, функц, хүснэгт, алдаа, файл/JSON/модуль, тест) **Монгол хэлээр**, ажилладаг жишээтэй тайлбарласан вэб сайт. «Төслийн туршилт» хичээлийн V.TK117 төсөл.

| Давхарга | Технологи | Хавтас |
|---|---|---|
| Frontend | Next.js 16 (React 19, TypeScript), CSS Modules | `frontend/` |
| Backend | Django 5.2 LTS + Django REST Framework | `backend/` |
| Өгөгдлийн сан | PostgreSQL 16 | `docker-compose.yml` |

Агуулгыг (хуудас, method, жишээ, нэр томьёо) **Django админд** бичиж засна. Засмагц сайт дээр шууд харагдана.

## Архитектур

```text
Хөтөч ──► Next.js (:3000) ──► Django REST API (:8000) ──► PostgreSQL (:5432)
            │  хуудсыг сервер талд зурна         │
            │  /api/* хүсэлтийг Django руу дамжуулна  └─► /admin — агуулга засах
```

- Хөтөч зөвхөн Next.js-тэй харилцана: `/api/*` хүсэлтийг Next.js Django руу дамжуулдаг (CORS шаардлагагүй).
- Код блокыг сервер талд өнгөлнө — хөтөчид нэмэлт скрипт очихгүй.
- Cookie, аналитик, гуравдагч талын скрипт байхгүй (NFR-02, NFR-03).

## Хавтасны бүтэц

```text
backend/
  config/                  settings.py (орчны хувьсагчаар), urls.py
  apps/content/            Хуудас, method, жишээ
    models/                section.py, page.py, entry.py, example.py — нэг загвар нэг файлд
    admin/                 section.py, page.py, entry.py (жишээ дотроо, "ажиллуулж шалгах" үйлдэл)
    api/                   serializers.py, views.py, urls.py
    services/              example_runner.py, content_checks.py, markdown_blocks.py
    management/commands/   check_content.py, run_examples.py
    fixtures/              initial_content.json — анхны агуулга (12 сэдэв, 114 method / ойлголт; OOP 21 хэсэг нуусан)
    tests/                 test_api.py, test_runner.py, test_checks.py
  apps/glossary/           Нэр томьёо (49) — загвар, API, админ, тест
  apps/search/             Хайлт (Монгол, англи) — services.py, тест
  apps/feedback/           "Алдаа мэдээлэх" мэдэгдэл — загвар, API, админ, тест
frontend/src/
  app/                     Хуудсууд (route бүр өөрийн хавтаст)
    page.tsx               S-01 Нүүр
    [section]/page.tsx     Бүлгийн тойм
    [section]/[page]/      S-02 Method хуудас
    search/                S-03 Хайлтын үр дүн
    glossary/              S-04 Нэр томьёо
    about/, not-found.tsx  Сайтын тухай, S-05 404
  components/
    layout/                SiteHeader, SidebarNav, MobileMenu, ThemeToggle, DocsLayout, SiteFooter
    content/               Markdown, CodeBlock, CopyButton, Callout, VersionBadge, Breadcrumbs, PageNav
    entry/                 EntryCard, ExampleBlock, EntryList
    search/                SearchButton, SearchDialog, SearchResultItem, useSearch
    toc/                   TableOfContents
    report/                ReportForm
    home/, glossary/       Нүүр ба толийн хэсгүүд
  lib/                     api/ (client, endpoints, types), markdown/, highlight.ts, toc.ts, site.ts
```

## Суулгах

Шаардлага: **Python 3.13+**, **Node.js 22+**, мөн **Supabase** (санал болгох) эсвэл компьютер дээрх **PostgreSQL 16** / Docker.

### 1. PostgreSQL

Docker-тэй бол:

```bash
docker compose up -d
```

Docker-гүй бол PostgreSQL суулгаад өгөгдлийн сан үүсгэнэ:

```sql
CREATE USER pydocs WITH PASSWORD 'pydocs' CREATEDB;
CREATE DATABASE pydocs OWNER pydocs;
```

### 2. Backend (Django)

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux, macOS: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env               # Windows: copy .env.example .env
python manage.py migrate
python manage.py loaddata initial_content initial_terms   # анхны агуулга (нэг удаа)
python manage.py createsuperuser   # админ хэрэглэгч
python manage.py runserver         # http://127.0.0.1:8000/admin
```

### 3. Frontend (Next.js)

Шинэ терминал нээнэ:

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev                        # http://localhost:3000
```

## Агуулга засах (Django админ)

Админ нь видео арын дэвсгэртэй нэвтрэх хуудастай (`backend/templates/admin/login.html`, видео: `backend/static/admin_login/`). Видеог солих бол `code-bg.mp4`-г ижил нэртэй MP4 (H.264, дуугүй) файлаар солино.

1. http://127.0.0.1:8000/admin руу нэвтэрнэ (байршуулсны дараа: `https://<сайт>.vercel.app/admin`).
2. **Method / функцууд** → method сонгож засна. Жишээ код ба хүлээгдэх гаралт нь доор нь байна.
   - Method бүр дор хаяж нэг жишээтэй байх ёстой — жишээгүй бол админ хадгалахгүй.
   - `input()` зэрэг гараас утга авдаг жишээнд «Автомат шалгалтаас алгасах»-ыг чагтална.
3. Жагсаалтаас method-уудыг чагтлаад **«Сонгосон method-уудын жишээг ажиллуулж шалгах»** үйлдлээр жишээг шууд шалгана (зөвхөн superuser).
4. Сайтаа сэргээвэл (refresh) өөрчлөлт харагдана.

Хуудасны оршил, тайлбар Markdown-аар бичигдэнэ. Сануулга бичих:

```text
:::tip Гарчиг
Текст...
:::
```

Төрөл: `tip`, `info`, `note`, `warning`.

Хэрэглэгчийн илгээсэн **алдааны мэдэгдэл** админы «Алдааны мэдэгдлүүд» хэсэгт ирнэ.

## Командууд

| Үйлдэл | Команд (`backend/` дотор) | Хүлээгдэх үр дүн |
|---|---|---|
| Агуулга шалгах (FR-08) | `python manage.py check_content` | Exit code 0 |
| Жишээ код шалгах (FR-07) | `python manage.py run_examples` | Exit code 0 |
| Тест | `python manage.py test` | Бүх тест амжилттай |
| Агуулгыг нөөцлөх | `python manage.py dumpdata content glossary --indent 1 > backup.json` | JSON файл |

| Үйлдэл | Команд (`frontend/` дотор) |
|---|---|
| Хөгжүүлэлт | `npm run dev` |
| TypeScript шалгах | `npm run typecheck` |
| Build / ажиллуулах | `npm run build` → `npm start` |

Алдааны код: `FM-01` хуудасны талбар дутуу · `SEC-01` синтакс, тайлбар эсвэл жишээ дутуу · `TERM-01` нэр томьёо хуудастай холбогдоогүй · `TIMEOUT` жишээ 5 секундээс удаан · `OUTPUT` гаралт таарахгүй.

## REST API

| Method | Зам | Утга |
|---|---|---|
| GET | `/api/nav` | Зүүн цэс: бүлэг, хуудсууд |
| GET | `/api/stats` | Нүүр хуудасны тоо |
| GET | `/api/sections/<section>` | Бүлгийн тойм |
| GET | `/api/pages/<section>/<page>` | Хуудас, method, жишээ, нэр томьёо |
| GET | `/api/terms` | Нэр томьёоны толь |
| GET | `/api/search?q=<үг>` | Хайлт (2-оос доошгүй тэмдэгт) |
| POST | `/api/reports` | Алдаа мэдээлэх (цагт 10 удаа) |

## Байршуулах (deploy): Supabase + Render + Vercel

| Хэсэг | Үйлчилгээ | Хаяг |
|---|---|---|
| PostgreSQL | Supabase (үнэгүй) | — |
| Django API + админ | Render (үнэгүй, `render.yaml`) | `https://<нэр>.onrender.com` |
| Next.js сайт | Vercel (үнэгүй) | `https://<нэр>.vercel.app` |

1. **Supabase:** шинэ төсөл (бүс: Singapore) → **Connect** → **Session pooler**-ийн хаягийг хуулж, `[YOUR-PASSWORD]`-ийг төслийн нууц үгээр солино. Direct connection биш — Render IPv6 дэмждэггүй.
2. **Render:** New → **Blueprint** → энэ GitHub репо. Асуухад `DATABASE_URL` (Supabase-ийн хаяг), `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_PASSWORD`, `FRONTEND_URL` (Vercel-ийн хаяг; эхэндээ мэдэхгүй бол дараа нь Environment хэсэгт нэмнэ)-ийг оруулна. Build (`backend/build.sh`) нь хүснэгт үүсгэж, анхны агуулгыг нэг удаа ачаалж, админ хэрэглэгч үүсгэнэ. Өгөгдлийн санд хуучин (3 бүлэгтэй) агуулга байвал `upgrade_content` команд түүнийг 12 сэдэвт агуулгаар нэг удаа солино.
3. **Vercel:** New Project → энэ репо → **Root Directory = `frontend`** → Environment Variable `DJANGO_API_URL = https://<нэр>.onrender.com` → Deploy. Хувьсагчийг өөрчилбөл **Redeploy** хийнэ (`/api` дамжуулалт build үед тогтдог).

Анхаарах:
- Render-ийн үнэгүй сервер 15 минут ашиглагдаагүй бол унтана; дараагийн хандалт ~1 минут хүлээнэ.
- Supabase-ийн үнэгүй төсөл 7 хоног идэвхгүй бол түр зогсоно; Supabase-ийн самбараас дахин асаана.
- `DATABASE_URL` нь нууц үгтэй — зөвхөн Render-ийн тохиргоо болон өөрийн `backend/.env`-д хадгална, Git-д хэзээ ч оруулахгүй.

Локал хөгжүүлэлтэд ч Supabase-ийг ашиглаж болно: `backend/.env`-д `DATABASE_URL`-ийг тавибал компьютертоо PostgreSQL суулгах шаардлагагүй.

## Холбоо барих

Г.Хосбаяр — Hosoointernet1@gmail.com
