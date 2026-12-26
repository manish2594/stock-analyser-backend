from abc import ABC, abstractmethod

from app.llm.schemas import LLMResponse


class BaseLLMProvider(ABC):

    @abstractmethod
    def generate(
        self,
        prompt: str,
        system_prompt: str
    ) -> LLMResponse:
        pass