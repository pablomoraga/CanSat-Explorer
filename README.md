# CanSat Explorer

Material del **Club Robótica Granada**. Web: https://pablomoraga.github.io/CanSat-Explorer/

Un satélite en una lata para Primaria (8-12 años): proyecto CanSat con la placa **ESP32 micro:STEAMakers**, la **shield Keyestudio V2**, los sensores **DHT22** y **BMP280**, y programación con **MicroBlocks**.

## Estructura

- `docs/`: la web generada (lista para GitHub Pages: *Settings → Pages → Deploy from branch → `main` / `docs`*).
- `fuente/`: generador en Python.
  - `build.py`: plantillas y generación.
  - `bloques.py`: dibuja los bloques de MicroBlocks en HTML/CSS.
  - `s_*.py`: contenidos de cada sección.
  - `estatico/`: CSS, JS e icono.

## Regenerar la web

```
python fuente/build.py
```

## Licencia

Contenidos © Pablo Moraga, CC BY-NC-ND 4.0.
