# MyTestLibrary

Небольшая Python-библиотека, которая решает задачу «горячей картошки» (round-robin исключение)
и содержит простой декоратор `track_time` для измерения времени выполнения функций.

## Установка
```
pip install -e .
```

## Использование
```python
from mytestlibrary import round_robin_survivor, track_time

players = ["Alice", "Bob", "Carol", "Dave"]
winner = round_robin_survivor(players, step=3)
print(winner)

@track_time
def compute():
    return sum(range(1_000_000))

compute()
```

## Тесты
```
python -m pytest
```
