#!/bin/bash

# 🚀 Setup New Project with AI-Optimized Templates
# Быстрое разворачивание нового проекта с готовыми шаблонами

set -e

echo "🎯 AI Project Setup - Starting..."

# Определяем тип проекта
echo "📋 Выберите тип проекта:"
echo "1) Data Science / ML"
echo "2) Web Application"  
echo "3) CLI Tool"
echo "4) Python Library"
echo "5) Custom (базовая структура)"

read -p "Введите номер (1-5): " project_type

# Создаем базовую структуру
echo "📁 Создаем базовую структуру..."

# Основные директории
mkdir -p {src,tests,docs,data,scripts,artifacts}
mkdir -p .cursor/rules

# Копируем Cursor правила
echo "⚙️ Настраиваем Cursor IDE..."
cp project-templates/cursor-config/rules/*.md .cursor/rules/

# Копируем промпты
echo "🤖 Устанавливаем AI промпты..."
cp -r project-templates/prompts/ .

# Выбираем структуру в зависимости от типа проекта
case $project_type in
    1)
        echo "🔬 Настройка Data Science проекта..."
        mkdir -p {data/{raw,processed,features,external},models,notebooks,reports}
        cp project-templates/memory-templates/memory-ds.md memory.md
        cp project-templates/project-structure/data-science/* . 2>/dev/null || true
        ;;
    2)
        echo "🌐 Настройка Web Application..."
        mkdir -p {app/{api,models,views},static,templates,migrations}
        cp project-templates/memory-templates/memory-web.md memory.md
        cp project-templates/project-structure/web-app/* . 2>/dev/null || true
        ;;
    3)
        echo "⚡ Настройка CLI Tool..."
        mkdir -p {cli,config,utils}
        cp project-templates/memory-templates/memory-template.md memory.md
        cp project-templates/project-structure/cli-tool/* . 2>/dev/null || true
        ;;
    4)
        echo "📦 Настройка Python Library..."
        mkdir -p {src/your_package,examples}
        cp project-templates/memory-templates/memory-template.md memory.md
        cp project-templates/project-structure/library/* . 2>/dev/null || true
        ;;
    *)
        echo "🔧 Настройка Custom проекта..."
        cp project-templates/memory-templates/memory-template.md memory.md
        ;;
esac

# Создаем базовые файлы
echo "📄 Создаем базовые файлы..."

# README
if [ ! -f README.md ]; then
    cp project-templates/docs-templates/README-template.md README.md
fi

# Requirements
if [ ! -f requirements.txt ]; then
    cat > requirements.txt << EOF
# Core dependencies
requests>=2.31.0
python-dotenv>=1.0.0

# Development dependencies  
pytest>=7.0.0
black>=23.0.0
flake8>=6.0.0

# Add your project-specific dependencies here
EOF
fi

# .env example
if [ ! -f .env.example ]; then
    cat > .env.example << EOF
# Example environment variables
# Copy this file to .env and fill in your values

# API Keys
# OPENAI_API_KEY=your_key_here
# ANTHROPIC_API_KEY=your_key_here

# Database
# DATABASE_URL=sqlite:///./data/app.db

# Application settings
DEBUG=true
LOG_LEVEL=INFO
EOF
fi

# .gitignore
if [ ! -f .gitignore ]; then
    cat > .gitignore << EOF
# Python
__pycache__/
*.py[cod]
*.egg-info/
.venv/
.env

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Project specific
artifacts/
logs/
*.log

# Data (be careful with sensitive data)
data/raw/
data/external/
!data/.gitkeep
EOF
fi

# Git hooks (опционально)
read -p "🔗 Установить Git hooks для автоматических проверок? (y/n): " install_hooks

if [ "$install_hooks" = "y" ]; then
    mkdir -p .git/hooks
    
    # Pre-commit hook
    cat > .git/hooks/pre-commit << 'EOF'
#!/bin/bash
# Запуск линтеров перед коммитом
echo "🔍 Running pre-commit checks..."

# Python linting
if command -v black &> /dev/null; then
    black --check . || (echo "❌ Black formatting failed" && exit 1)
fi

if command -v flake8 &> /dev/null; then
    flake8 . || (echo "❌ Flake8 linting failed" && exit 1)
fi

echo "✅ Pre-commit checks passed"
EOF
    chmod +x .git/hooks/pre-commit
    echo "✅ Git hooks установлены"
fi

# Инициализация виртуального окружения
read -p "🐍 Создать виртуальное окружение Python? (y/n): " create_venv

if [ "$create_venv" = "y" ]; then
    python3 -m venv .venv
    echo "✅ Виртуальное окружение создано (.venv/)"
    echo "💡 Активируйте его: source .venv/bin/activate"
fi

# Финальная настройка
echo ""
echo "🎉 Проект успешно настроен!"
echo ""
echo "📋 Следующие шаги:"
echo "1. Активируйте виртуальное окружение: source .venv/bin/activate"
echo "2. Установите зависимости: pip install -r requirements.txt"
echo "3. Настройте .env файл с вашими ключами"
echo "4. Откройте проект в Cursor IDE"
echo "5. Проверьте что .cursor/rules загружены в Settings → Rules"
echo "6. Начните разработку, используя промпты из prompts/"
echo ""
echo "📚 Документация:"
echo "- memory.md - память проекта (обновляйте по ходу разработки)"
echo "- prompts/ - готовые цепочки для AI-ассистентов"
echo "- .cursor/rules/ - правила поведения AI в проекте"
echo ""
echo "🚀 Готово к продуктивной разработке с AI!"
