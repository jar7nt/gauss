# Демонстрация ЦПТ (CLT)

Простое настольное приложение на Python, демонстрирующее центральную предельную теорему.
Скрипт генерирует M экспериментов, в каждом берется выборка размера N, строится гистограмма средних.

## Требования
- Python 3.x
- Зависимости из `requirements.txt`

## Установка
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск
```bash
python gauss.py
```

Параметры:
- `--experiments` — количество экспериментов (M)
- `--sample-size` — размер выборки (N)

Пример:
```bash
python gauss.py --experiments 200 --sample-size 50
```
