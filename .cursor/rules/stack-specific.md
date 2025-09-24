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

## Code Organization
```
src/
├── llm/              # LLM abstraction layer
├── agents/           # Agent implementations  
├── tools/            # Agent tools and operations
└── data/             # Data processing utilities

tests/
├── unit/             # Unit tests
├── integration/      # Integration tests
└── fixtures/         # Test data and mocks
```

## Error Handling Strategy
- Graceful degradation when LLM unavailable
- User-friendly error messages
- Comprehensive logging for debugging
- Retry mechanisms for transient failures
