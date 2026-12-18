# ARA 1450 · Mercurio y el Sol

[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Atrapa al planeta veloz en su paso más ancho lejos del resplandor.

## Qué hace

Mercurio nunca se aleja mucho del Sol en nuestro cielo, así que el momento lo es todo. Este planificador local resuelve la órbita excéntrica de Mercurio (ecuación de Kepler, elementos aproximados estándar), informa elongación, fase, distancias y tamaño angular para cualquier fecha, busca la próxima mayor elongación y lista los raros tránsitos solares.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo (determinista, sin conexión)

```console
$ ./bin/ara1450 demo
ARA 1450 · Mercury and the Sun — 2026-12-18
  elongation: 8.37° (west) · phase: 97.4%
  Sun 0.4611 AU · Earth 1.4269 AU · disc 4.72 arcsec
  next greatest elongation: 27.41° · 2027-03-17 (west)
  next transit: 2032-11-13
```

## Cómo ejecutarlo

Cero dependencias, solo biblioteca estándar. El servidor escucha solo en `127.0.0.1`: nada sale de tu máquina. La interfaz web es trilingüe (EN por defecto, PT, ES) con preferencia de idioma guardada.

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

## Pruebas

`make check` runs the full suite (core math, trilingual UI key parity across EN/PT/ES, README links, server health), regenerates `assets/grafico.svg` and diffs it byte for byte.

## Privacidad

Local por diseño: sin cuentas, sin telemetría, sin peticiones externas, sin CDN. Tus datos nunca salen de esta computadora.

## Límites honestos

Elementos aproximados, buenos hasta cerca de un grado: ayuda de planificación, no una efeméride. Nunca apuntes óptica al Sol; cazar a Mercurio cerca del Sol es peligroso.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA de agentes locales y privados.
