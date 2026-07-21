from typing import Any

from openai import OpenAI

from app.config import (
    DEEPSEEK_API_KEY,
    DEEPSEEK_BASE_URL,
    DEEPSEEK_MODEL,
)

client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url=DEEPSEEK_BASE_URL,
)


class LLMService:
    @staticmethod
    def chat(
        messages: list[dict[str, Any]],
        tools: list | None = None,
        temperature: float = 0,
    ):
        """
        Gửi messages tới LLM.

        Parameters
        ----------
        messages : list
            Danh sách messages theo format OpenAI.

        tools : list | None
            Tool schema (Function Calling)

        temperature : float
            Độ sáng tạo của model.

        Returns
        -------
        ChatCompletionMessage
            message của model
        """

        try:
            kwargs = {
                "model": DEEPSEEK_MODEL,
                "messages": messages,
                "temperature": temperature,
            }

            if tools:
                kwargs["tools"] = tools

            response = client.chat.completions.create(**kwargs)

            return response.choices[0].message

        except Exception as e:
            print(f"LLM Error: {e}")
            raise