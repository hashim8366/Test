# Khittah Backend (FastAPI)

Production-oriented backend foundation for Khittah (Qudurat/ Tahsili) with Arabic/English readiness, JWT + RBAC, Alibaba Cloud deployment guidance, and API v1 surface.

## Stack
- FastAPI + SQLAlchemy
- JWT auth + RBAC (student, instructor, center_admin, platform_admin, support)
- PostgreSQL (RDS/PolarDB ready), Redis ready
- OpenAPI/Swagger at `/docs`

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
cp .env.example .env
uvicorn app.main:app --reload
```

## API coverage
Implemented v1 endpoint groups:
- Auth
- Courses
- Enrollments
- Content
- Assessments
- Payments
- Centers

## Alibaba Cloud deployment mapping
- Compute: ECS or ACK using Docker image
- DB: ApsaraDB RDS / PolarDB (PostgreSQL)
- Cache: ApsaraDB for Redis
- Storage: OSS (store `oss_key` metadata; sign URL via backend)
- CDN: Alibaba CDN in front of OSS/static assets
- Queue: RocketMQ/MNS for async notifications and events
- Monitoring: CloudMonitor + application logs

## Security controls (baseline)
- JWT authentication with exp claims
- Password hashing (bcrypt)
- RBAC route guards
- CORS policy by environment
- Input validation (Pydantic)
- Rate limiting (SlowAPI)
- TLS and at-rest encryption expected via cloud services and DB settings

## Database
- Full schema file: `docs/database_schema.sql`

## Testing
```bash
pytest
```

## Timeline estimate
- MVP (Auth, Courses, Enrollment, Payments, Content basics): 8-12 weeks
- Full platform feature set: 20-28 weeks
- QA/security/load testing hardening: 4-6 weeks
- Staging->Production launch and optimization: 2-3 weeks

## Notes
- Saudi market readiness: +966 phone pattern, SAR currency, Asia/Riyadh timezone, Friday-Saturday weekend awareness in scheduling design.
- AI integrations should be hosted separately and consumed via secure service interfaces.
