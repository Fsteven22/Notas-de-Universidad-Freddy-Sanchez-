# ADR-003: Usar PostgreSQL como base de datos principal

## Estado
Aceptado

## Contexto
Necesitamos base de datos relacional para el módulo de matrícula. Requisitos: ACID, JSON, extensiones geoespaciales, replicación.

## Decisión
Usar PostgreSQL 15+.

## Consecuencias
- ✅ JSONB nativo, PostGIS, replicación streaming
- ❌ Más complejo que SQLite
- ❌ Requiere operador/DevOps