class Agent:
    def __init__(self, name, tools):
        self.name = name
        self.tools = {tool.__name__: tool for tool in tools}

    def run(self, tool_name, input):
        if tool_name not in self.tools:
            raise ValueError(f"Tool '{tool_name}' not found")
        return self.tools[tool_name](input)
