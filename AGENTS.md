
# AGENTS.md

весь python с зависимостями в venv

## Project Overview

Чат-бот для групп, который умеет отвечать на вопросы по контексту чатов и делать саммари

## Tech Stack

- Python 3.13+
- Type hints
- Pyright
- pytest
- SQLite
- aiogram

## Architecture

### Core
Содержит все абстракции и интерфейсы, базовую логику, core НЕЛЬЗЯ изменять

### Platforms
Содержит реализации ботов и фунгкций под конкретные мессенджеры и платформы

### Database
Содержит всю работу связанную с БД, общается с ядром через DataRepo интерфейс

### Provider
Содержит всю работу связанную с API нейросетей и самими нейросетями

## Development Rules

- Не изменяй готовые абстрактные классы и интерфейсы сам, можно только сказать о какой-то проблеме
- Пиши функции и классы согласно имеющейся архитектуре
- Не создавай дополнительные абстаркции без причины
- не меняй core

## Testing

- Add tests for new functionality.
- Run pytest after modifying application logic.
- Ensure Pyright reports no new type errors.

## Restrictions

- Do not put platform-specific code inside Core.
- Do not access the database directly from platform adapters.
- Do not place application initialization logic inside repositories.
