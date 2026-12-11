# TP3 · Procesamiento de Imágenes I

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5.0-5C3EE8?logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.5-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.11-11557C)

Trabajo Práctico N° 3 de **Procesamiento de Imágenes I (IA 4.4)**, Tecnicatura Universitaria en Inteligencia Artificial, FCEIA – Universidad Nacional de Rosario. 2° semestre 2026.

**Detección de carril:** en los videos `ruta_1.mp4` y `ruta_2.mp4`, grabados desde un auto en una ruta, se detectan las dos líneas que delimitan el carril por el que circula y se genera un video con esas líneas resaltadas en azul.

## Contenido

- [Librerías y versiones](#librerías-y-versiones)
- [Instalación](#instalación)
- [Uso](#uso)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Cómo funciona](#cómo-funciona)
- [Integrantes](#integrantes)

## Librerías y versiones

| Librería | Versión |
|---|---|
| Python | 3.14.10 |
| opencv-python | 5.0.0.93 |
| numpy | 2.5.2 |
| matplotlib | 3.11.1 |

## Instalación

```bash
git clone https://github.com/Julianrapanelli/PDI-TP3-G18.git
cd PDI-TP3-G18
python -m venv .venv
source .venv/bin/activate        # en Windows: .venv\Scripts\activate
pip install opencv-python==5.0.0.93 numpy==2.5.2 matplotlib==3.11.1
```

## Uso

Desde la raíz del repositorio:

```bash
python deteccion_carril.py                 # procesa los dos videos
python deteccion_carril.py ruta_1          # solo uno (ruta_1 o ruta_2)
python deteccion_carril.py --sin-ventanas  # no muestra ventanas, solo guarda los resultados
```

Mientras se reproduce un video, `q` lo corta y pasa al siguiente. Los videos generados quedan en `resultados/ruta_1_carril.mp4` y `resultados/ruta_2_carril.mp4`.

## Estructura del repositorio

```
.
├── README.md
├── deteccion_carril.py    # detección de carril en ambos videos
├── data/                  # videos de entrada
├── docs/
│   ├── enunciado_TP3_2026_C2.pdf
│   └── material/          # ejemplos de la cátedra
└── resultados/            # videos con el carril resaltado
```

## Cómo funciona

*En desarrollo.*

## Integrantes

- Julián Rapanelli
- Candela Stefano
