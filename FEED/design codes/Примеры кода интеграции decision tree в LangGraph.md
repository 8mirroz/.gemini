<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# Примеры кода интеграции decision tree в LangGraph агента

LangGraph реализует decision trees через conditional edges и routing functions, где граф ветвится динамически на основе состояния (state). Это идеально для UI-дизайн агентов: агент решает "mobile-first?" → layout node или "accessibility check?" → validation branch.[^1][^2][^3]

## Базовая структура графа

Определите State (TypedDict), nodes (функции), conditional_edges (router-функцию) и compile graph.[^2]

```python
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class UIDesignState(TypedDict):
    messages: list[BaseMessage]
    platform: str  # 'mobile', 'web', etc.
    needs_accessibility: bool
    layout: str
    final_ui: str

def decide_platform(state: UIDesignState) -> Literal["mobile_node", "web_node"]:
    # Decision tree logic
    if "mobile" in state["messages"][-1].content.lower():
        return "mobile_node"
    return "web_node"

def mobile_node(state: UIDesignState) -> dict:
    return {"platform": "mobile", "layout": "Responsive Scaffold"}

def web_node(state: UIDesignState) -> dict:
    return {"platform": "web", "layout": "Flexbox Grid"}

def accessibility_router(state: UIDesignState) -> Literal["access_check", END]:
    if state["needs_accessibility"]:
        return "access_check"
    return END

def access_check(state: UIDesignState) -> dict:
    return {"needs_accessibility": True, "final_ui": "Flutter UI with ARIA"}

# Build graph
workflow = StateGraph(UIDesignState)
workflow.add_node("platform_decide", lambda s: {"platform": s["platform"]})
workflow.add_node("mobile_node", mobile_node)
workflow.add_node("web_node", web_node)
workflow.add_node("access_check", access_check)

workflow.set_entry_point("platform_decide")
workflow.add_conditional_edges("platform_decide", decide_platform, {"mobile_node": "mobile_node", "web_node": "web_node"})
workflow.add_conditional_edges("mobile_node", accessibility_router, {"access_check": "access_check", END: END})
workflow.add_conditional_edges("web_node", accessibility_router, {"access_check": "access_check", END: END})

app = workflow.compile()
```


## Пример invoke для UI-задачи

```python
result = app.invoke({"messages": [{"role": "user", "content": "Дизайн мобильного login экрана с accessibility"}], "needs_accessibility": True})
print(result["final_ui"])  # "Flutter UI with ARIA"
```

Router-функция (should_loop в LATS) проверяет условия, как depth > 5 или solution found.[^1]

## Продвинутый: Tree Search (LATS)

Для глубокого поиска используйте Monte-Carlo tree search с nodes как expand/reflect.[^1]

```python
class Node:  # Simplified from LATS
    def __init__(self, messages, reflection):
        self.messages = messages
        self.children = []
        self.value = 0
        self.visits = 0

def should_loop(state):  # Conditional edge
    root = state["root"]
    if root.is_solved or root.height > 5:
        return END
    return "expand"

# Graph с start → expand loop
```

Интегрируйте с Flutter: nodes генерируют Dart-код по ветвям (e.g., Scaffold для mobile).[^4][^2]

Для вашего стека протестируйте в Jupyter с OpenAI/ChatOpenAI и Tavily для research UI-паттернов.
<span style="display:none">[^10][^11][^5][^6][^7][^8][^9]</span>

<div align="center">⁂</div>

[^1]: https://langchain-ai.github.io/langgraph/tutorials/lats/lats/

[^2]: https://realpython.com/langgraph-python/

[^3]: https://www.youtube.com/watch?v=_pnW2KhbOUw

[^4]: https://www.kaggle.com/code/marcinrutecki/langgraph-simplified

[^5]: interests.web_development.cursor_rules

[^6]: https://blog.swmansion.com/building-ai-agents-with-langgraph-part-1-4-a-basic-chatbot-ac4d2ad10bed

[^7]: https://www.getzep.com/ai-agents/langgraph-tutorial/

[^8]: https://learnopencv.com/how-to-build-a-github-code-analyser-agent/

[^9]: https://www.baihezi.com/mirrors/langgraph/tutorials/lats/lats/index.html

[^10]: https://www.youtube.com/watch?v=WwHzqmD7gjM

[^11]: https://langfuse.com/guides/cookbook/example_langgraph_agents

