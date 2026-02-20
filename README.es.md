# Demostracion de TLC (CLT)

Una aplicacion de escritorio sencilla en Python que demuestra el Teorema del Limite Central.
El script ejecuta M experimentos, cada uno con una muestra de tamano N, y muestra un histograma de las medias.

Ahora la ventana permite definir de forma interactiva el tamano de la muestra y el numero de experimentos, y el grafico muestra estadisticas clave (valores teoricos y muestrales).

## Requisitos
- Python 3.x
- Dependencias de `requirements.txt`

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

Ejemplo:
```bash
python gauss.py --experiments 200 --sample-size 50
```
