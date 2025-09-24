# Agent Development Chain

## System Prompt
You are a senior AI/ML engineer specializing in multi-agent systems and LLM integration.

## Usage Template
```
Контекст: @.cursor/rules/stack-specific.md, @memory.md, @src/llm/base.py
Задача: [Описание задачи агента]

Выполни разработку агента по следующим этапам:

1) AGENT DESIGN: роль, инструменты, workflow
2) LLM INTEGRATION: провайдер, промпты, fallbacks
3) TOOLS: реализация с error handling  
4) TESTING: unit tests + integration scenarios
5) DEPLOYMENT: конфигурация и мониторинг
```

## Step-by-Step Process

### 1. AGENT DESIGN
```python
# Define agent role and capabilities
class DataAnalysisAgent:
    """Agent for automated data analysis and insights."""
    
    role: str = "Data Analyst"
    capabilities: List[str] = [
        "data_profiling",
        "statistical_analysis", 
        "visualization_generation",
        "insight_extraction"
    ]
    
    def __init__(self, llm_client: LLMClient):
        self.llm = llm_client
        self.tools = self._initialize_tools()
```

### 2. LLM INTEGRATION
```python
# Structured prompts for agent
AGENT_SYSTEM_PROMPT = """
You are a Data Analysis Agent. Your role is to:
1. Analyze datasets and identify patterns
2. Generate insights and recommendations
3. Create visualizations when helpful
4. Explain findings in business terms

Always use the available tools for data processing.
If uncertain, ask for clarification.
"""

# Fallback responses
FALLBACK_RESPONSES = {
    "analysis": "I can provide basic statistical summary of your data.",
    "visualization": "I can create standard plots for your dataset.", 
    "insights": "I can identify key patterns in the data."
}
```

### 3. TOOLS IMPLEMENTATION
```python
from typing import Protocol
from dataclasses import dataclass

@dataclass
class ToolResult:
    success: bool
    data: Any = None
    error: str = None

class DataTool(Protocol):
    def execute(self, df: pd.DataFrame, **kwargs) -> ToolResult: ...

class ProfileTool:
    """Generate data profile and statistics."""
    
    def execute(self, df: pd.DataFrame, **kwargs) -> ToolResult:
        try:
            profile = {
                "shape": df.shape,
                "missing_values": df.isnull().sum().to_dict(),
                "data_types": df.dtypes.to_dict(),
                "numerical_summary": df.describe().to_dict()
            }
            return ToolResult(success=True, data=profile)
        except Exception as e:
            return ToolResult(success=False, error=str(e))
```

### 4. TESTING STRATEGY
```python
# Unit tests for agent components
def test_agent_initialization():
    """Test agent initializes with required components."""
    agent = DataAnalysisAgent(mock_llm_client)
    assert agent.role == "Data Analyst"
    assert len(agent.capabilities) > 0

def test_tool_execution():
    """Test tools execute successfully."""
    tool = ProfileTool()
    result = tool.execute(sample_dataframe)
    assert result.success
    assert "shape" in result.data

# Integration tests
def test_agent_end_to_end():
    """Test complete agent workflow."""
    agent = DataAnalysisAgent(llm_client)
    result = agent.analyze_dataset(test_data, "Find key insights")
    assert result.success
    assert len(result.insights) > 0
```

### 5. DEPLOYMENT CONFIGURATION
```python
# Agent configuration
@dataclass
class AgentConfig:
    llm_provider: str = "ollama"
    model_name: str = "llama3.1"
    temperature: float = 0.2
    max_retries: int = 3
    timeout: int = 30
    
    @classmethod
    def from_env(cls) -> "AgentConfig":
        return cls(
            llm_provider=os.getenv("LLM_PROVIDER", "ollama"),
            model_name=os.getenv("OLLAMA_MODEL", "llama3.1"),
            temperature=float(os.getenv("AGENT_TEMPERATURE", "0.2"))
        )
```

## Common Agent Patterns

### Tool Registration
```python
class Agent:
    def __init__(self):
        self.tools = {}
    
    def register_tool(self, name: str, tool: Callable):
        """Register a tool with the agent."""
        self.tools[name] = tool
    
    def execute_tool(self, tool_name: str, **kwargs) -> ToolResult:
        """Execute a registered tool."""
        if tool_name not in self.tools:
            return ToolResult(success=False, error=f"Tool {tool_name} not found")
        
        try:
            result = self.tools[tool_name](**kwargs)
            return ToolResult(success=True, data=result)
        except Exception as e:
            return ToolResult(success=False, error=str(e))
```

### Multi-step Workflows
```python
class WorkflowAgent:
    """Agent that executes multi-step workflows."""
    
    def execute_workflow(self, steps: List[Dict[str, Any]]) -> List[ToolResult]:
        """Execute a sequence of steps."""
        results = []
        context = {}
        
        for step in steps:
            # Pass previous results as context
            step_kwargs = {**step.get("params", {}), **context}
            result = self.execute_tool(step["tool"], **step_kwargs)
            results.append(result)
            
            # Update context for next step
            if result.success:
                context.update(result.data or {})
            
        return results
```

### Error Recovery
```python
class ResilientAgent:
    """Agent with comprehensive error handling."""
    
    def safe_execute(self, operation: Callable, *args, **kwargs) -> ToolResult:
        """Execute operation with retry and fallback."""
        for attempt in range(self.config.max_retries):
            try:
                result = operation(*args, **kwargs)
                return ToolResult(success=True, data=result)
            except Exception as e:
                logger.warning(f"Attempt {attempt + 1} failed: {e}")
                if attempt == self.config.max_retries - 1:
                    return self._fallback_response(operation.__name__, str(e))
                time.sleep(2 ** attempt)  # Exponential backoff
    
    def _fallback_response(self, operation_name: str, error: str) -> ToolResult:
        """Provide fallback when all retries fail."""
        fallback = FALLBACK_RESPONSES.get(operation_name, "Operation failed")
        return ToolResult(success=False, error=f"Fallback: {fallback}. Original error: {error}")
```

## Quality Checklist

### Agent Development
- [ ] Clear role and capability definition
- [ ] Structured prompt engineering
- [ ] Comprehensive error handling
- [ ] Tool interface standardization
- [ ] Configuration via environment

### Testing Coverage
- [ ] Unit tests for all tools
- [ ] Integration tests for workflows
- [ ] Error scenario testing
- [ ] Performance benchmarking
- [ ] Fallback mechanism validation

### Production Readiness
- [ ] Logging and monitoring
- [ ] Configuration management
- [ ] Graceful degradation
- [ ] Resource management
- [ ] Documentation completeness

Use this chain for developing robust, production-ready AI agents!
