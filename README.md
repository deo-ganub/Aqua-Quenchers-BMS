# Aqua Quenchers Business Management System

Android app for the Aqua Quenchers Water Refilling Station (General Mariano Alvarez, Cavite). The Owner uses a tablet and the Staff use a phone. Both record customers, orders, pickups, deliveries, walk-in counter orders, payments and expenses in one shared Supabase (PostgreSQL) backend. The Owner can also see the dashboard, expenses, the financial summary (PDF) and settings.

Group 6 · III-BCSAD · University of Makati · S.Y. 2026–2027
Ganub, Deo Joseph B. · Miraña, Sandy · Pastorpide, Gian Paolo L. · Sy, Szenica Audrey B.

## Repository map

| Folder | What it holds |
|---|---|
| `app/` | Native Java/XML Android app (Android 10+). Main code: `app/src/main/java/com/aquaquenchers/bms/` |
| `supabase/` | Database migrations (`migrations/`), Edge Functions for username sign-in and staff accounts (`functions/`), Auth settings (`config.toml`) |
| `backend/tests/` | Disposable-database SQL tests (`run_suite.py` runs them all) |
| `classifier/` | Offline Python training of the expense-category classifier: TF-IDF, softmax regression with gradient descent, weighted Multinomial Naive Bayes, suggestion policy (ALGOCOM) |
| `classifier-java/` | The same classifier for the app, in plain Java (model loading, prediction, policy, benchmark harness) |
| `admin/` | Administrator runbooks: account security, first Owner set-up, recovery and privacy procedures |
| `docs/ias/` | Information Assurance and Security: security controls, implementation links, Privacy Policy and Terms drafts, Philippine laws used |
| `docs/security/` | Security reviews (OWASP, Owner module, database privacy) |
| `docs/` | Requirements traceability, API and schema, known limitations, work state |
| `evidence/` | Logs of the tests that the docs link to; older logs are in `evidence/archive/` |
| `.github/workflows/` | Security scanning and the private backup workflow |

## Build the app

Use Android Studio (JDK 17+), Android SDK 35.

```bash
./gradlew assembleDebug testDebugUnitTest :classifier-java:selfTest
```

Put only the public `AQ_SUPABASE_URL` and `AQ_SUPABASE_ANON_KEY` in Gradle properties or environment variables. Never put a service-role key in the app or in this repository. The debug APK is written to `app/build/outputs/apk/debug/`.

## Backend

Apply the files in `supabase/migrations/` in order to a **development** Supabase project, then deploy `supabase/functions/`. Read `admin/ACCOUNT_SECURITY.md` first. Run the SQL tests on a local PostgreSQL 17 with `python3 backend/tests/run_suite.py`; they create and drop their own database and must never point at a hosted database.

## Expense classifier (ALGOCOM)

```bash
python3 -m venv .venv
.venv/bin/pip install -r classifier/requirements.txt
PYTHONPATH=classifier .venv/bin/python -m unittest discover -s classifier/tests
./gradlew :classifier-java:selfTest
```

The benchmark notebook (v5, 80/20 split, 10,000 synthetic remarks) runs this code at a pinned commit. Results are on synthetic data; an Owner-reviewed dataset and tablet timing are still needed before release. The Owner always confirms the category, and manual entry is always available.

## Status

See `docs/WORK_STATE.md` for the current state and `docs/KNOWN_LIMITATIONS.md` for what is still open. No production deployment has been made.
