# ADR-001: Migración de Infraestructura de Sitio Personal a Cloudflare Pages

## Estado
Aprobado

## Contexto
El sitio web personal (`miguel-carvajal`) dependía anteriormente de un contenedor Docker corriendo un servidor web dinámico Python/Flask sobre Google Cloud Run (`mx-coatl-aicondesa-workshop02`).

Debido a problemas de facturación (billing) y costos operativos innecesarios para un sitio de portafolio/CV, se decidió migrar la arquitectura hacia un modelo de **Generación Estática + Cloudflare Pages**.

## Decisión
Se formaliza el cambio hacia una arquitectura **JAMstack / Estática** hospedada en **Cloudflare Pages**:

```text
               ┌───────────────────────┐
               │  career/resume.yaml   │
               └───────────┬───────────┘
                           │ make site
                           ▼
               ┌───────────────────────┐
               │    site_data.json     │
               └───────────┬───────────┘
                           │ python3 build.py
                           ▼
               ┌───────────────────────┐
               │     dist/ (Static)    │
               │   - index.html (EN)   │
               │   - es/index.html (ES)│
               │   - static/ (Assets)  │
               └───────────┬───────────┘
                           │ git push main
                           ▼
               ┌───────────────────────┐
               │    Cloudflare Pages   │
               │ miguel-carvajal.pages │
               └───────────────────────┘
```

1. **Compilación Estática (`build.py`):**
   - Jinja2 pre-renderiza las plantillas en `dist/index.html` (Inglés) y `dist/es/index.html` (Español).
   - Los activos estáticos (`static/css/style.css`, `static/assets/CV-Miguel-Carvajal.pdf`) se sirven directamente sin servidores intermedios.

2. **Entorno de Producción y Previews:**
   - **Rama `main` (Producción):** Despliega automáticamente a la URL principal: `https://miguel-carvajal.pages.dev`.
   - **Ramas `feat/*` (Preview):** Despliegan a subdominios aislados de pruebas para cambios y revisiones antes de mergear a `main`.

## Consecuencias
* **Costo $0 USD:** Eliminación total de costos de infraestructura y sorpresas de facturación en GCP.
* **Rendimiento:** CDN Global de Cloudflare con tiempo de respuesta < 50ms.
* **Seguridad:** Eliminación de la superficie de ataque de servidor/Flask/Docker en runtime.
* **Cero Mantenimiento:** Los despliegues son automáticos tras cada `git push`.
