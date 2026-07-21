from app.services.llm_service import LLMService

class AgentService:

    @staticmethod
    def chat(user_message):

        messages = ...

        while True:

            message = LLMService.chat(
                messages,
                TOOLS
            )

            if not message.tool_calls:

                return message.content

            tool_result = ToolExecutor.execute(
                message.tool_calls
            )

            messages.append(
                message
            )

            messages.append(
                tool_result
            )