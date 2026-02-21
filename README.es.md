# Demostracion de TLC (CLT)

Una aplicacion de escritorio sencilla en Python que demuestra el Teorema del Limite Central.
El script ejecuta M experimentos, cada uno con una muestra de tamano N, y muestra un histograma de las medias.

La ventana permite definir rangos y valores actuales para el numero de experimentos y el tamano de la muestra. Tambien incluye animacion de parametros y un grafico de sigma frente al parametro.

## Que muestra la aplicacion
Esta es una ilustracion visual del Teorema del Limite Central. Tomamos valores aleatorios muchas veces, calculamos su promedio y luego observamos la distribucion de esos promedios.

Si el tamano de la muestra es fijo y aumentas el numero de experimentos, la curva en forma de campana se vuelve mas suave: se ve mejor la forma real, pero su ancho casi no cambia.

Si aumentas el tamano de la muestra, los promedios se dispersan menos: la campana se estrecha y se convierte en un pico alrededor del promedio. Esa es la idea central del TLC: el promedio vuelve la distribucion mas normal y mas concentrada.

## Requisitos del sistema
- Python 3.x
- Dependencias de `requirements.txt`
- GUI disponible (`tkinter`)

Nota para Linux (Ubuntu/Debian): puede requerirse el paquete de sistema `python3-tk`.

## Instalacion
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecucion
```bash
python gauss.py
```

Parametros:
- `--experiments` — numero de experimentos (M)
- `--sample-size` — tamano de muestra (N)
- `--experiments-min`, `--experiments-max` — rango de M
- `--sample-size-min`, `--sample-size-max` — rango de N
- `--frames` — numero de cuadros de animacion

Ejemplo:
```bash
python gauss.py --experiments 200 --sample-size 50 --frames 60
```
