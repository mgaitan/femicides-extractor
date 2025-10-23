# 📰 femicides-extractor (beta)

Herramienta en Python para **extraer datos estructurados** de noticias sobre femicidios en medios argentinos.
Usa [`trafilatura`](https://trafilatura.readthedocs.io) para limpiar el texto y [Simon Willison’s `llm`](https://llm.datasette.io/en/stable/schemas.html) para obtener resultados validados con **Pydantic** a partir de modelos como Gemini, GPT-4o o Claude.

---

## ⚙️ Uso rápido

Requiere [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
uvx git+https://github.com/mgaitan/femicides-extractor <URL>
```

Ejemplo:

export LLM_MODEL=gemini-2.5-flash
export LLM_GEMINI_KEY="tu_api_key"

```
uvx git+https://github.com/mgaitan/femicides-extractor <URL NOTICIA SOBRE FEMICIDIO>
```

Devuelve un JSON con campos como víctimas, sospechosos, fecha, lugar y otros datos relevantes.

## Configuración

Variables de entorno admitidas por [`llm`](https://llm.datasette.io/en/stable/usage.html):

| Variable | Descripción | Ejemplo |
|-----------|-------------|----------|
| `LLM_MODEL` | Modelo por defecto | `gemini-2.0-flash` |
| `LLM_GEMINI_KEY` | API key de Gemini (`llm-gemini`) | `ya29...` |
| `OPENAI_API_KEY` | API key de OpenAI | `sk-...` |
| `ANTHROPIC_API_KEY` | API key de Anthropic | `sk-ant-...` |
