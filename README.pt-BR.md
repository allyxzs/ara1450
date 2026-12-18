# ARA 1450 · Mercúrio e o Sol

[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Pegue o planeta veloz no seu passo mais largo para longe do brilho.

## O que faz

Mercúrio nunca se afasta muito do Sol no nosso céu, então o momento é tudo. Este planejador local resolve a órbita excêntrica de Mercúrio (equação de Kepler, elementos aproximados padrão), informa elongação, fase, distâncias e tamanho angular para qualquer data, procura a próxima maior elongação e lista os raros trânsitos solares.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (determinística, offline)

```console
$ ./bin/ara1450 demo
ARA 1450 · Mercury and the Sun — 2026-12-18
  elongation: 8.37° (west) · phase: 97.4%
  Sun 0.4611 AU · Earth 1.4269 AU · disc 4.72 arcsec
  next greatest elongation: 27.41° · 2027-03-17 (west)
  next transit: 2032-11-13
```

## Como rodar

Zero dependências, só biblioteca padrão. O servidor escuta só em `127.0.0.1` — nada sai da sua máquina. A interface web é trilíngue (EN padrão, PT, ES) com preferência de idioma salva.

```bash
./bin/ara1450 demo                 # deterministic offline demo
./bin/ara1450 plan exemplo/plano.json
./bin/ara1450 grafico assets/grafico.svg
./bin/ara1450 serve                # http://127.0.0.1:14500
make check                        # tests + chart diff + demo + example
```

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1450","porta":14500}`
- `GET /api/demo` → demo result as JSON
- `POST /api/plan` → JSON body like `exemplo/plano.json`, result as JSON

## Testes

`make check` runs the full suite (core math, trilingual UI key parity across EN/PT/ES, README links, server health), regenerates `assets/grafico.svg` and diffs it byte for byte.

## Privacidade

Local por desenho: sem contas, sem telemetria, sem requisições externas, sem CDN. Suas entradas nunca saem deste computador.

## Limites honestos

Elementos aproximados, bons até cerca de um grau — ajuda de planejamento, não efeméride. Nunca aponte óptica para o Sol; caçar Mercúrio perto do Sol é perigoso.

## Licença

MIT © 2026 allyxzs. Parte da família ARA de agentes locais e privados.
