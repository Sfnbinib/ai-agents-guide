# 🎯 Ready-to-Use: AI Agents Stack

## Current Stack Configuration

**Project Type**: AI Agents with Data Processing  
**Primary Language**: Python 3.10+  
**Domain**: Multi-LLM Agents, Data Cleaning, Analytics

### Core Libraries
```
# LLM & AI
requests>=2.31.0          # HTTP for API calls
python-dotenv>=1.0.0      # Environment configuration
pydantic>=2.0.0           # Data validation and settings

# Data Processing  
pandas>=2.0.0             # Data manipulation
numpy>=1.24.0             # Numerical computing
openpyxl>=3.1.0           # Excel support
pyarrow>=12.0.0           # Parquet support

# Web & UI
streamlit>=1.28.0         # Dashboard and UI
matplotlib>=3.7.0         # Plotting
seaborn>=0.12.0           # Statistical visualization

# ML (Optional)
scikit-learn>=1.3.0       # Machine learning
```

### Development Tools
```
# Code Quality
black>=23.0.0             # Code formatting
flake8>=6.0.0             # Linting
mypy>=1.5.0               # Type checking
isort>=5.12.0             # Import sorting

# Testing
pytest>=7.4.0             # Testing framework
pytest-cov>=4.1.0         # Coverage reporting
hypothesis>=6.82.0        # Property-based testing

# Documentation
mkdocs>=1.5.0             # Documentation generator
mkdocs-material>=9.1.0    # Material theme
```

## Cursor Rules Configuration

### 📁 .cursor/rules/stack-specific.md
```markdown
# AI Agents Stack Rules

## LLM Integration Patterns
- Use factory pattern for LLM client selection
- Always handle API failures gracefully
- Implement retry logic with exponential backoff
- Configuration via environment variables only

## Data Processing Standards
- pandas for data manipulation
- Type hints for all DataFrame operations  
- Schema validation with pydantic
- Explicit error handling for file operations

## Agent Architecture
- Stateless agent design
- Tool interfaces with typed inputs/outputs
- Comprehensive logging for debugging
- Fallback mechanisms for LLM failures

## Testing Requirements
- Integration tests for LLM interactions
- Mock external API calls in tests
- Data validation tests for all inputs
- End-to-end workflow testing
```

### 📁 prompts/agent-specific.md
```markdown
# Agent Development Chain

Контекст: @.cursor/rules/stack-specific.md, @memory.md
Задача: [Описание задачи агента]

1) AGENT DESIGN: роль, инструменты, workflow
2) LLM INTEGRATION: провайдер, промпты, fallbacks  
3) TOOLS: реализация с error handling
4) TESTING: unit tests + integration scenarios
5) DEPLOYMENT: конфигурация и мониторинг
```

## Memory Template for Current Project

### 📁 memory-ai-agents.md
```markdown
# AI Agents Guide - Project Memory

## Architecture Decisions

### LLM Strategy
- **Multi-provider approach**: Ollama (local) + OpenAI (cloud)
- **Graceful degradation**: Demo mode when LLM unavailable
- **Factory pattern**: Easy switching between providers
- **Configuration**: Environment variables (.env)

### Data Processing
- **pandas-first**: Primary data manipulation library
- **Multiple formats**: CSV, Excel, Parquet, JSONL support
- **Schema validation**: Input validation before processing
- **Error handling**: Graceful failures with user feedback

### Agent Framework
- **Operation-based**: Predefined set of data cleaning operations
- **Plan-execute pattern**: LLM generates plan, engine executes
- **Tool abstraction**: Typed interfaces for all operations
- **Fallback mode**: Works without LLM for basic operations

## Technology Choices

### Why Ollama + OpenAI?
- **Local development**: Ollama for privacy and speed
- **Production flexibility**: OpenAI for reliability
- **Cost optimization**: Use local when possible
- **Fallback strategy**: Multiple options prevent vendor lock-in

### Why pandas over alternatives?
- **Ecosystem maturity**: Extensive tooling and community
- **Format support**: Built-in readers for multiple formats
- **Performance**: Good enough for typical data sizes
- **Familiarity**: Team expertise and documentation

### Agent Architecture Rationale
- **Simplicity**: Easy to understand and extend
- **Reliability**: Predictable behavior with fallbacks
- **Extensibility**: New operations easily added
- **Debugging**: Clear separation of concerns

## Current Implementation

### Completed Components
- [x] LLM abstraction (Ollama + OpenAI clients)
- [x] Data processing engine (8 operations)
- [x] Demo mode with intelligent fallbacks
- [x] Multi-format support (CSV, Excel, Parquet, JSONL)
- [x] Integration testing framework
- [x] Comprehensive documentation

### Known Limitations
- **Large files**: Memory constraints for >100MB files
- **Complex operations**: Limited to predefined operations
- **Error recovery**: Basic retry logic only
- **Monitoring**: Minimal production monitoring

## Lessons Learned

### What Works Well
- **Factory pattern**: Makes LLM switching trivial
- **Demo mode**: Enables development without API keys
- **Typed interfaces**: Prevents many runtime errors
- **Environment config**: Easy deployment configuration

### What to Improve Next
- **Streaming processing**: For larger datasets
- **Custom operations**: Plugin system for domain-specific operations
- **Better monitoring**: Metrics and alerting
- **Performance optimization**: Profiling and optimization

## Development Workflow

### Daily Process
1. **New feature** → new chat with startup phrase
2. **Plan first** → architecture before implementation  
3. **Small increments** → testable chunks
4. **Test immediately** → avoid debugging later
5. **Update memory** → document decisions

### Model Selection Strategy
- **Planning/Architecture** → Claude 3.5 Sonnet
- **Implementation** → GPT-4o or GPT-4o Mini
- **Documentation** → Claude 3.5 Sonnet
- **Debugging** → GPT-4o
```

## Quick Setup Commands

### Initial Project Setup
```bash
# Copy templates to new project
cp -r project-templates/ /path/to/new-project/
cd /path/to/new-project/

# Run automated setup
./project-templates/setup-new-project.sh

# Install AI Agents stack
pip install -r requirements-ai-agents.txt
```

### requirements-ai-agents.txt
```
# === AI Agents Stack ===

# Core LLM Integration
requests>=2.31.0
python-dotenv>=1.0.0  
pydantic>=2.0.0

# Data Processing
pandas>=2.0.0
numpy>=1.24.0
openpyxl>=3.1.0
pyarrow>=12.0.0

# Optional: OpenAI integration
# openai>=1.0.0

# Web Interface
streamlit>=1.28.0
matplotlib>=3.7.0
seaborn>=0.12.0

# Development Tools
black>=23.0.0
flake8>=6.0.0
mypy>=1.5.0
pytest>=7.4.0
pytest-cov>=4.1.0

# ML (if needed)
scikit-learn>=1.3.0
```

### Configuration Template (.env)
```bash
# === AI Agents Configuration ===

# LLM Provider
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1

# Optional: OpenAI
# OPENAI_API_KEY=sk-your-key
# OPENAI_MODEL=gpt-4o-mini

# Agent Settings
AGENT_TEMPERATURE=0.2
AGENT_MAX_TOKENS=500

# Development
DEBUG=true
LOG_LEVEL=INFO
```

## Typical Workflow Commands

### Development
```bash
# Start new feature
# → Open Cursor, new chat, use startup phrase from prompts/

# Quick tests
python -m pytest tests/ -v

# Code quality
black src/ tests/
flake8 src/ tests/
mypy src/

# Integration test
python test_integration.py
```

### Data Processing
```bash
# Basic agent usage
python agent.py data.csv --analyze

# Custom processing
python agent.py data.csv --request "clean and normalize dates" --output processed.xlsx

# Multiple formats
python agent.py data.parquet --request "remove duplicates" --output clean.csv
```

### Deployment
```bash
# Environment setup
source .venv/bin/activate
pip install -r requirements-ai-agents.txt

# Configure LLM
cp config.env.example .env
# Edit .env with your settings

# Test deployment
python test_integration.py
```

## Integration with Cursor

### Recommended Workflow
1. **Copy templates** to project root
2. **Configure .cursor/rules/** with stack-specific rules
3. **Set up prompts/** for agent development
4. **Initialize memory.md** with project context
5. **Configure models** in Cursor Settings → Models

### Daily Usage
- **New task** → startup phrase + @-references
- **Model selection** → Claude for planning, GPT-4o for coding
- **Testing** → comprehensive before commit
- **Documentation** → update memory.md

**Result**: Production-ready AI Agents development with maximum efficiency! 🚀
