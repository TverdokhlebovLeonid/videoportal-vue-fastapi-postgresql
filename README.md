# VideoPortal

Открытый видеопортал: Vue 3 + FastAPI + PostgreSQL.

**Статус: проект в разработке.** Сейчас поднята основа: каркас FastAPI с проверкой `/api/health` и каркас Vue 3 с Vite и Tailwind CSS. Каталог, авторизация, загрузка и просмотр видео ещё не подключены.

## Стек

| Слой | Технологии |
|------|------------|
| Frontend | Vue 3, TypeScript, Vite, Tailwind CSS 4 |
| API | FastAPI |

## Структура

```
frontend/     Vue SPA
backend/      FastAPI
```

## Локальный запуск

Backend:

```bash
cd backend
uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Проверка: http://127.0.0.1:8000/api/health

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Приложение: http://localhost:5173

---

# VideoPortal

Open-source video portal: Vue 3 + FastAPI + PostgreSQL.

**Status: in development.** The FastAPI skeleton with `/api/health` and the Vue 3 + Vite + Tailwind shell are in place. Catalog, auth, upload, and playback are not connected yet.

## Local run

Backend: `uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000`  
Frontend: `npm install` then `npm run dev` in `frontend/`.
