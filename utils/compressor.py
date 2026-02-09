from typing import List, Dict, Any, Optional
from utils.router import MultiModelRouter

class ContextCompressor:
    """
    Умная система сжатия контекста для Swarm.
    Сжимает рассуждения, логи и промежуточные данные, оставляя критический код.
    """
    
    def __init__(self, router: MultiModelRouter):
        self.router = router

    async def compress(self, context_text: str, target_ratio: float = 0.3) -> str:
        """
        Сжимает текст контекста через резюмирование (Summarization).
        target_ratio: желаемое соотношение сжатия.
        """
        if len(context_text) < 500:
            return context_text
            
        print(f"   📉 Compressing context ({len(context_text)} chars)...")
        
        prompt = f"""
        Compress the following technical context from an AI Swarm deliberation.
        - REMOVE: Verbose explanations, greetings, repetitive logs.
        - KEEP: Final decisions, specific architectural requirements, and CODE SNIPPETS.
        - MODE: Dense technical summary.
        
        Context to compress:
        {context_text}
        """
        
        compressed = await self.router.generate(
            prompt, 
            system_prompt="You are a data compression expert. Compress technical logs into a dense summary without losing critical code logic."
        )
        
        print(f"   📉 Compression complete: {len(context_text)} -> {len(compressed)} chars.")
        return compressed

    def extract_code(self, text: str) -> List[str]:
        """Извлекает блоки кода из текста для защиты при сжатии."""
        import re
        return re.findall(r'```(?:python|javascript|css|html)?\n(.*?)```', text, re.DOTALL)
