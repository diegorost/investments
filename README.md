# Investments

Conjunto de mini-aplicaciones web relacionadas con inversiones y mercados financieros. La mayoría son sitios estáticos (`index.html`). Los que necesitan datos en vivo incluyen un Worker de Cloudflare en la subcarpeta `worker/` (`index.js` + `wrangler.toml`), que actúa como proxy hacia la API de Yahoo Finance. Cada Worker es independiente del resto.

Proyectos con Worker activo: `price-date`, `stock-exchanges` y `ticker-analysis`. `investing-calculator` es estático y no tiene Worker. `miners-tracking` es una app de Python (Flask) que consulta Yahoo Finance directamente, sin Worker.

## Proyectos

### investing-calculator
Calculadora de interés compuesto. Permite simular el crecimiento de una inversión según aportes, tasa de interés y plazo, mostrando el resultado en un gráfico (Chart.js). Sitio estático, sin Worker. Incluye toggle de tema claro/oscuro.

### price-date
Consulta de precios de entrada y salida para uno o varios tickers. Dado un ticker y dos fechas, devuelve el precio de cada fecha (con la fecha efectiva de cotización) y el retorno porcentual entre ambas. El Worker expone `/price?ticker=...&entry=...&exit=...` sobre Yahoo Finance.

### stock-exchanges
Visualización del estado de los principales mercados e índices bursátiles ("World Markets"): S&P 500, NASDAQ, Dow Jones, Russell 2000, VIX, forex, futuros/metales, mineras, una sección Tech (ETFs tecnológicos y apalancados) y acciones chilenas seleccionadas. El Worker (`/api/yahoo`) trae las cotizaciones desde Yahoo Finance. El frontend organiza las secciones en un layout de 3 columnas con drag-and-drop, cuyo orden se guarda en `localStorage`, e incluye toggle de tema claro/oscuro.

### ticker-analysis
Análisis detallado de un ticker individual, con datos diarios e intradía desde Yahoo Finance (`/api/ticker` y `/api/intraday`). Incluye:
- Gráfico de precio (o % de cambio) con rango de fechas por presets o personalizado, zoom/pan y reset de zoom.
- Indicadores calculados en el cliente: SMA, EMA, RSI y VWAP, además de toggles para mostrar/ocultar Open/High/Low/Close.
- Gráfico de drawdown y grid de estadísticas del período seleccionado.
- Comparación con otros tickers superpuestos en el mismo gráfico.
- Tablas de Top Highs & Lows intradía (10/15/20/30) ordenables por columna.
- Exportación a CSV y toggle de tema claro/oscuro/clásico.

### miners-uplift
Dashboard estático de ETFs de empresas mineras, organizado en tres pestañas de metal: **Gold Miners** (GDX, GDXJ, RING, AUAU), **Silver Miners** (SIL, SILJ, SLVP) y **Copper Miners** (COPX, ICOP, COPP, COPJ, COPA). Cada ETF muestra sus holdings con precio actual, máximo de 52 semanas, % bajo el máximo, tier y peso, con filtros y orden por columna. Los holdings están embebidos en `index.html`.

Los precios vienen del Worker (`worker/`) sobre Yahoo Finance: `/api/etf-prices` devuelve precio, máximo de 52 semanas y AUM (`totalAssets`, que requiere cookie y crumb de Yahoo) de cada ETF, y `/api/stock-prices` los precios de los holdings. Si el AUM no está disponible, la página conserva el último valor. Hay botones de refresco por metal y auto-refresco de 15 minutos en horario de mercado de EE.UU.

Los holdings de cobre salen de los CSV de la carpeta `copper/` en la raíz del repo, cada uno con la fecha de su archivo (COPA al 11-dic-2026; el resto al 10-dic-2026). Los holdings sin símbolo en Yahoo (p. ej. Minsur, Cerro Verde, Philex) se muestran con precio `TBD`. Los tiers de cobre son estimados.

### miners-tracking
Dashboard en Python (Flask) para seguir la cartera modelo de The Daily Gold Premium (edición #1015, 29-nov-2026) y una lista de recompra (Snowline Gold y New Pacific Metals). Por cada empresa muestra precio actual, máximo de 52 semanas (ATH), % bajo el ATH, tier, cambio de precio (hoy, 5D, 1M, 3M, 6M, YTD, 1Y) mediante un selector, peso en la cartera y rating.

- Precios desde la API de chart de Yahoo Finance, la misma que usa el Worker de miners-uplift (ahora en `archive/`).
- Tiers tomados de miners-uplift; para Liberty Gold y Unico Silver se calculan por capitalización.
- Cada tabla tiene filtros por columna, orden (asc/desc/reset) y recuerda filtros, orden y período al recargar.
- Caché y auto-refresh de 5 minutos.
- Empresas y pesos en `companies.py`.

Ejecución local:
```
cd miners-tracking
pip install -r requirements.txt
python app.py        # abre http://127.0.0.1:5000
```
Es una web app que solo corre en el computador donde se ejecuta; aún no está publicada en internet.

## Archivo (`archive/`)

Versiones anteriores de proyectos, reemplazadas por las versiones actuales:

- **investing-calculator-py**: versión en Python de la calculadora de interés compuesto.
- **miners-uplift**: dashboard de ETFs de empresas mineras de oro y plata (RING, AUAU, GDX, GDXJ, SLVP, SIL, SILJ), con holdings y precios. Su Worker (`archive/miners-uplift/worker`) expone `/api/etf-prices` y `/api/stock-prices`. Incluye barra de estado con botones de refresco y auto-refresco de 15 minutos durante el horario de mercado de EE.UU.
- **miners-uplift-py**: versión en Python de miners-uplift, con app Flask y generación de HTML.
- **price-date-py**: versión en Python de price-date.
- **stock-exchanges-py**: versión en Python de stock-exchanges.
- **strategy-trackers**, **strategy-trackers-api** y **strategy-trackers-py**: seguimiento de estrategias, en versión estática con su API (Worker), y en Python.
- **ticker-analysis-py**: versión en Python de ticker-analysis.
