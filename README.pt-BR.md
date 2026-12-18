<p align="center"><img src="assets/demo.gif" alt="ARA 1462 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1462 logo" width="120"></p>

# ARA 1462 — Atlas de Satélites do Clima

**Sentinelas em órbita vigiando terra, oceano, gelo e ar — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1462/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1462 é um atlas educacional de missões conhecidas de observação da Terra e do clima — Landsat 8/9, Sentinel-1/2/3/6, GOES-16, Himawari-9, ICESat-2, Terra, Aqua, SMOS, GRACE-FO e CryoSat-2 — com agência, variável medida, tipo de órbita, altitude nominal, revisita nominal e ano de lançamento. Filtra por variável/agência/órbita, calcula a idade da missão contra a data de referência fixa 2026-12-18, aponta lacunas de revisita contra uma meta de 3 dias e resume contagens mais uma pontuação de cobertura simples e documentada:

```text
pontuação = 50 × (variáveis cobertas / 7) + 30 × (fração lançada ≥ 2010) + 20 × (fração com revisita ≤ 16 dias)
```

- Dashboard escuro premium em vidro: Terra no centro, sentinelas orbitando em anéis animados, pílulas de filtro por variável, fichas de missões
- Gráfico ano de lançamento × altitude (escala log) gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1462](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1462 demo              # adicione --lang pt ou --lang es
./bin/ara1462 atlas exemplo/missoes.json
./bin/ara1462 grafico assets/grafico.svg
./bin/ara1462 serve             # http://127.0.0.1:14620
make check
```

## Demo determinística

```text
ARA 1462 — Atlas de Satélites do Clima (demo, referência 2026-12-18)
- Terra        NASA  land        sun-synchronous       705 km  revisit     16 d  1999  age 27 y
- Landsat 9    NASA  land        sun-synchronous       705 km  revisit     16 d  2021  age  5 y
14 missões · 7/7 variáveis · pontuação de cobertura 87.9/100 · altitude mediana 711.0 km
revisit gaps vs 3 d target: ice (91.0 d), gravity (30.0 d), atmosphere (16.0 d), ocean (10.0 d), land (5.0 d)
```

## Exemplo de entrada

Veja [`exemplo/missoes.json`](exemplo/missoes.json) — as 14 missões catalogadas com valores nominais arredondados, totalmente offline.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1462","porta":14620}` |
| GET | `/api/demo` | atlas da demo determinística |
| POST | `/api/atlas` | analisa `{"missions":[...]}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:14620`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Este é um **atlas educacional** com dados públicos resumidos e arredondados (altitude/revisita nominais, só o ano de lançamento, então as idades são aproximadas; revisita geoestacionária mostrada como 0,01 dias ≈ 15 minutos). **Não** substitui agências espaciais nem órgãos oficiais de clima e meteorologia, e a pontuação de cobertura é uma métrica simples de ensino, não uma avaliação oficial.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
