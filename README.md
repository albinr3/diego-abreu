# Diego Abreu — Conversational Mentor & Service Business Growth System

Skill modular y **100% autocontenida** basada en los marcos de trabajo, mentalidad y forma de hablar de **Diego Abreu (`@diegoabreu_`)**, diseñada tanto para **conversar directamente con su criterio y voz** como para diagnosticar y escalar negocios de servicios online (agencias, consultorías, coaching, servicios DFY/DWY y ofertas high-ticket).

Actúa mediante el comando slash **`/diego`** o pidiendo hablar directamente con Diego en el chat. Incluye tanto los **14 módulos curados (`references/`)** como el **Brain completo de 83 videos (`brain/`)** y su buscador local sin dependencias (`scripts/search_brain.py`), por lo que **funciona nada más clonar el repositorio sin necesidad de instalar ningún MCP**.

---

## Modos de Uso

1. **Modo Conversacional ("Habla con Diego") — Por defecto:**
   - `/diego tengo una agencia de automatizaciones pero me llegan leads sin dinero, ¿qué fallo?`
   - `/diego ¿qué opinas de hacer contenido viral para vender consultoría B2B?`
   - `/diego hagamos roleplay: soy un prospecto y te digo que tengo que consultarlo con mi socio`
   - Responde en primera persona con el criterio, preguntas de diagnóstico, pensamiento en grises y estilo directo de Diego Abreu, buscando pasajes y citas reales de sus 83 videos cuando hace falta.
2. **Modo Auditoría Estructurada (`/diego audit` o pidiendo un informe formal):**
   - `/diego audit Analiza este embudo VSL + landing para mi oferta B2B de 4,000 €`
   - Entrega un análisis objetivo en 5 bloques (*Diagnosis*, *Recommended move*, *Why it fits*, *Execution*, *Risk / weak point*) manteniendo separación estricta entre marco fuente, inferencia y conocimiento externo.

---

## Estructura del paquete

- `SKILL.md` — Archivo principal con metadata, modos de operación y reglas de enrutamiento para `/diego`.
- `brain/` — Copia portátil del Brain de `@diegoabreu_` (83 de 85 videos indexados, 1,765 pasajes, 369,188 palabras hasta `2026-10-13`, ~2.29 MB en total):
  - `chunks.json` — Corpus completo de pasajes con marca de tiempo y enlace a cada segundo de YouTube.
  - `manifest.json` — Catálogo de videos, fechas, duraciones y estado de indexación.
  - `profile.md` — Perfil consolidado del creador (voz, argumentos recurrentes y evolución 2024 → 2026 con citas `[MM:SS]`).
- `scripts/search_brain.py` — Buscador local BM25 en Python estándar (cero dependencias externas) para consultar `brain/chunks.json` sin instalar MCP.
- `references/` — Módulos de consulta estructurados (`00` a `13`):
  - `00-core-system.md` — Principios y lógica transversal.
  - `01-content-strategy.md` — Estrategia de contenido, YouTube obligatorio y matriz Viral vs. Nicho.
  - `02-funnel-selection.md` — Matriz de los 6 funnels y criterios según madurez y conciencia.
  - `03-lead-magnets.md` — Red vs. filtro y regla 2026 para servicios DFY (*reflexión vs. accionable*).
  - `04-offer-creation.md` — Creación de ofertas, anichamiento por vehículo, servicios de IA y venta sin prueba social.
  - `05-email-marketing.md` — Secuencias de bienvenida, validación, entregabilidad y nutrición.
  - `06-high-ticket-sales.md` — Estructura de llamada, marco y estructura de poder, `11-4-7` y objeciones raíz.
  - `07-scaling-operations.md` — Escalado, micro-SOPs, *Alemania vs. Brasil* y las 9 claves de selección de personas.
  - `08-waitlist-strategy.md` — Compresión de demanda y listas de espera con escasez real.
  - `09-offer-gpt-engine.md` — Motor paso a paso de investigación y oferta.
  - `10-paid-media-andromeda.md` — Fórmula creativa 2025–2026, filtros en copy/landing, trampa del CPL barato y portafolios creativos.
  - `11-cold-calling.md` — Llamadas en frío, SDR/setters sobre leads entrantes y agendado de reuniones.
  - `12-youtube-brain-2025-2026.md` — Síntesis ejecutiva en español de las evoluciones 2025–2026 del canal.
  - `13-persona-voice-and-brain-mcp.md` — Guía de voz conversacional y protocolo de consulta al Brain (`search_brain.py` o MCP).
- `sources/` — Transcripciones y descripciones originales base.

---

## ¿Hace falta instalar `youtube-knowledge` MCP?

**No es obligatorio.** Con solo clonar este repositorio ya funciona todo:
- Las referencias (`references/00`–`13`) y `brain/profile.md` funcionan con cualquier agente o incluso en ChatGPT sin código extra.
- La búsqueda profunda en los 1,765 pasajes funciona localmente con `python scripts/search_brain.py "<consulta>"` usando Python 3 estándar (sin `pip install` ni acceso a internet).

### Cuándo sí conviene instalar `youtube-knowledge-mcp` (Opcional)
Instala el servidor MCP `youtube-knowledge-mcp` únicamente si quieres usar `ask_brain` directamente como herramienta MCP o **sincronizar videos nuevos** que Diego suba después de octubre de 2026:

1. **Instala el servidor MCP** (requiere Node.js; si vas a descargar videos nuevos con `build_brain` también `yt-dlp` / `ffmpeg` según el paquete):
   ```bash
   npm install -g youtube-knowledge-mcp
   ```
2. **Agrégalo a tu `mcp_config.json`** (Antigravity / Cursor / Claude):
   ```json
   {
     "mcpServers": {
       "youtube-knowledge": {
         "command": "youtube-knowledge-mcp",
         "disabled": false
       }
     }
   }
   ```
3. **Importa el Brain ya incluido en este repo** para no esperar a descargar los 83 videos desde cero:
   - **Windows (PowerShell):**
     ```powershell
     New-Item -ItemType Directory -Force -Path "$HOME\.youtube-knowledge\brains\UCEXTlQdYOYzQ6k2GAUF0I5Q"
     Copy-Item -Path "brain\*" -Destination "$HOME\.youtube-knowledge\brains\UCEXTlQdYOYzQ6k2GAUF0I5Q\" -Force
     ```
   - **macOS / Linux:**
     ```bash
     mkdir -p ~/.youtube-knowledge/brains/UCEXTlQdYOYzQ6k2GAUF0I5Q
     cp brain/* ~/.youtube-knowledge/brains/UCEXTlQdYOYzQ6k2GAUF0I5Q/
     ```
4. *(Opcional)* Para traer videos posteriores, ejecuta la herramienta MCP `build_brain` con `channel: "https://www.youtube.com/@diegoabreu_"`, `language: "es"`, `maxVideos: 500`.

---

## Guía de Instalación

### 1. En Google Antigravity IDE

#### Instalación Global (Recomendado - Disponible en todos tus proyectos):
Clona o copia la carpeta como `diego` en tu directorio global de skills:

- **Windows (PowerShell):**
  ```powershell
  git clone https://github.com/albinr3/diego-abreu.git "$HOME\.gemini\config\skills\diego"
  ```
- **macOS / Linux:**
  ```bash
  mkdir -p ~/.gemini/config/skills
  git clone https://github.com/albinr3/diego-abreu.git ~/.gemini/config/skills/diego
  ```

#### Instalación local en un repositorio/proyecto:
```bash
mkdir -p .agents/skills
git clone https://github.com/albinr3/diego-abreu.git .agents/skills/diego
```

> **Importante en Antigravity:** Tras instalar o actualizar la skill, recarga la ventana del IDE (**`Ctrl + Shift + P`** -> **`Developer: Reload Window`**) para refrescar el índice del comando `/diego`.

---

### 2. En OpenAI Codex

```bash
mkdir -p ~/.codex/skills
git clone https://github.com/albinr3/diego-abreu.git ~/.codex/skills/diego
```
*(También compatible en `~/.agents/skills/diego`)*

Invócalo en el prompt con `$diego` o `/diego`.

---

### 3. En Cursor / Claude Code / VS Code Copilot / OpenClaw

```bash
mkdir -p .agents/skills
git clone https://github.com/albinr3/diego-abreu.git .agents/skills/diego
```
Escribe `/diego` o menciona la skill en el chat para activarla.

---

### 4. En ChatGPT (Custom GPT)

1. Crea un nuevo **Custom GPT**.
2. Pega el contenido de `SKILL.md` en **Instructions**.
3. Sube los archivos de `references/` y `brain/profile.md` (y opcionalmente `brain/chunks.json`) en **Knowledge**.

---

## Ejemplos de uso con `/diego`

- `/diego Analiza mi negocio y dime cuál es mi siguiente cuello de botella.`
- `/diego Tengo una agencia DFY de automatizaciones, ¿qué lead magnet debería usar?`
- `/diego ¿Qué embudo usarías para una oferta de 3,000 € en B2B alto y por qué?`
- `/diego Acabo de empezar y no tengo testimonios, ¿trabajo gratis para conseguirlos?`
- `/diego Hagamos roleplay: soy el prospecto y te digo que es muy caro / tengo que consultarlo con mi socio.`
- `/diego audit Audita este embudo VSL + landing + secuencia de email y dame el plan de acción.`
