# Demo App (FastAPI + PostgreSQL)

## التشغيل
    docker compose up --build

## التجربة
    curl http://localhost:8000/health
    curl -X POST http://localhost:8000/notes -H "Content-Type: application/json" -d '{"text":"hello"}'
    curl http://localhost:8000/notes

المتوقع من /health:  {"status":"ok","db":"connected"}

## الإيقاف
    docker compose down        # يوقف ويحافظ على البيانات
    docker compose down -v     # يوقف ويمسح البيانات
