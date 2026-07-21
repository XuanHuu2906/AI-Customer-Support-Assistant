import json

class ToolExecutor:

    @staticmethod
    def execute(tool_call):

        tool_name = tool_call.function.name

        arguments = json.loads(
            tool_call.function.arguments
        )

        tool = TOOLS[tool_name]

        result = tool(**arguments)

        return result