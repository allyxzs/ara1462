<p align="center"><img src="assets/demo.gif" alt="ARA 1462 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1462 logo" width="120"></p>

# ARA 1462 — Atlas de Satélites del Clima

**Centinelas en órbita vigilando tierra, océano, hielo y aire — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1462/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1462 es un atlas educativo de misiones conocidas de observación de la Tierra y del clima — Landsat 8/9, Sentinel-1/2/3/6, GOES-16, Himawari-9, ICESat-2, Terra, Aqua, SMOS, GRACE-FO y CryoSat-2 — con agencia, variable medida, tipo de órbita, altitud nominal, revisita nominal y año de lanzamiento. Filtra por variable/agencia/órbita, calcula la edad de la misión contra la fecha de referencia fija 2026-12-18, señala brechas de revisita contra una meta de 3 días y resume conteos más una puntuación de cobertura simple y documentada:

```text
puntuación = 50 × (variables cubiertas / 7) + 30 × (fracción lanzada ≥ 2010) + 20 × (fracción con revisita ≤ 16 días)
```

- Panel oscuro premium de cristal: la Tierra en el centro, centinelas orbitando en anillos animados, píldoras de filtro por variable, fichas de misiones
- Gráfico año de lanzamiento × altitud (escala log) generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1462](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1462 demo              # añade --lang pt o --lang es
./bin/ara1462 atlas exemplo/missoes.json
./bin/ara1462 grafico assets/grafico.svg
./bin/ara1462 serve             # http://127.0.0.1:14620
make check
```

## Demo determinista

```text
ARA 1462 — Atlas de Satélites del Clima (demo, referencia 2026-12-18)
- Terra        NASA  land        sun-synchronous       705 km  revisit     16 d  1999  age 27 y
- Landsat 9    NASA  land        sun-synchronous       705 km  revisit     16 d  2021  age  5 y
14 misiones · 7/7 variables · puntuación de cobertura 87.9/100 · altitud mediana 711.0 km
revisit gaps vs 3 d target: ice (91.0 d), gravity (30.0 d), atmosphere (16.0 d), ocean (10.0 d), land (5.0 d)
```

## Ejemplo de entrada

Mira [`exemplo/missoes.json`](exemplo/missoes.json) — las 14 misiones catalogadas con valores nominales redondeados, totalmente sin conexión.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1462","porta":14620}` |
| GET | `/api/demo` | atlas de la demo determinista |
| POST | `/api/atlas` | analiza `{"missions":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:14620`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Este es un **atlas educativo** con datos públicos resumidos y redondeados (altitud/revisita nominales, solo el año de lanzamiento, así que las edades son aproximadas; revisita geoestacionaria mostrada como 0,01 días ≈ 15 minutos). **No** sustituye a las agencias espaciales ni a los organismos oficiales de clima y meteorología, y la puntuación de cobertura es una métrica simple de enseñanza, no una evaluación oficial.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
