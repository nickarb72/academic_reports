# Academic Reports CLI tool

CLI-утилита для генерации отчетов об успеваемости студентов из CSV-файлов.

## Возможности

- Расчет средней успеваемости студентов
- Обработка нескольких CSV-файлов
- Возможность добавлять новые отчеты (система плагинов)

## Установка и запуск

### Клонирование репозитория
```bash
git clone <repository-url>
cd <project-directory>
```

### Запуск утилиты
#### Предварительные требования
- Python 3.10+
- pip (менеджер пакетов Python)
- virtualenv (рекомендуется)

#### Создание виртуального окружения
```bash
# Создание виртуального окружения
python -m venv venv

# Активация для Linux/macOS
source venv/bin/activate

# Активация для Windows
venv\Scripts\activate
```
#### Установка зависимостей
```bash
pip install -r requirements.txt
```
#### Запуск из терминала
```bash
python -m src.main --files students1.csv students2.csv --report student-performance
```

## Результат работы

<p align="center"><img  src="./readme_assets/1.png" width="70%"></p>

## Покрытие тестами

<p align="center"><img  src="./readme_assets/2.png" width="70%"></p>
