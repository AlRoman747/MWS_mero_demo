from src.llm_client import LLMClient
from src.support_tool import SupportTool

client = LLMClient()
support_tool = SupportTool(domain="Парикмахерская")

while text := input():
    if support_tool.can_handle(text):
        answer = support_tool.run(text)
        print(answer)
    else:
        print(False)