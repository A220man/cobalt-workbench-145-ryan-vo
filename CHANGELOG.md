# Changelog

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- Package directory resolution API with CRUD endpoints
- Package specifier resolution (exact name and scoped packages)
- Frontend PackageDirsPanel with create, read, update, delete, and resolve operations
- JSON validation for package.json with real-time visual feedback
- Backend tests for PackageDir API (12 tests), services (10 tests), and models (4 tests)
- Frontend tests for PackageDirsPanel component
- Dashboard integration showing PackageDirsPanel alongside cache and import maps

## 1.2.0 — work-in-progress checkpoint
## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-10-23

### Added
- FastAPI backend with SQLite persistence
- React + TypeScript + Vite frontend
- Import cache management API (CRUD, invalidation, stats)
- Import maps API (CRUD with scopes support)
- Dashboard UI with cache entry table and import maps panel
- Dockerfiles for backend and frontend
- Docker Compose for local development
- Backend tests (pytest): 15 API tests, 9 service tests, 4 model tests
- Frontend tests (vitest): Dashboard, StatusBadge, StatCard
- README with architecture diagram and API reference
- MIT License

### Technical Details
- Backend: FastAPI 0.115, SQLAlchemy 2.0, Pydantic 2.9
- Frontend: React 18, TypeScript 5.6, Vite 5, Vitest 2.1
- Database: SQLite with automatic schema creation
- Container: Non-root users, health checks## [1.7.1] - 2026-11-29

### Added
- TypeScript transpile configuration UI integration
- Backend: `TsTranspileService` with list, get, create, update, delete configs
- Backend: API routes `/api/transpile-configs` CRUD endpoints
- Frontend: `TsTranspileConfig` types, API client, hook, and `TranspileConfigsPanel` component
- Frontend: Dashboard integration showing transpile configs panel with create/edit/delete operations
- Frontend: `useTranspileConfigs` hook for managing transpile configuration state

### Changed
- Updated `Dashboard.tsx` to include `TranspileConfigsPanel` in the UI grid
- Updated `feature-plan.json` to mark `typescript-transpile-node-modules` as complete

### Technical Details
- Backend: FastAPI with SQLAlchemy 2.0, Pydantic 2.9 models and routers
- Frontend: React 18, TypeScript 5.6, Vite 5, Vitest 2.1
- New API endpoints: `GET /api/transpile-configs`, `GET /api/transpile-configs/{id}`, `POST /api/transpile-configs`, `PATCH /api/transpile-configs/{id}`, `DELETE /api/transpile-configs/{id}`
