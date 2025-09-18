from ai_agents_guide import SimpleAgent


def echo_tool(prompt: str) -> str:
    return f"echo: {prompt}"


def dummy_llm(prompt: str) -> str:
    return f"LLM ответ на: {prompt[:60]}..."


def main() -> None:
    agent = SimpleAgent(llm=dummy_llm, tools=[echo_tool])
    result = agent.run("собери список шагов для настройки агента")
    print(result)


if __name__ == "__main__":
    main()
