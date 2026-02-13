
import tiktoken
import openai
import os
import re

DEFAULT_MODEL = "gpt-4o-mini"
MAX_TOKENS = 120000 

def count_tokens(text, model="gpt-4o"):
    try:
        encoding = tiktoken.encoding_for_model(model)
        return len(encoding.encode(text))
    except KeyError:
        return len(text.split()) # Fallback

def summarize_content(content, max_length=500):
    client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    try:
        response = client.chat.completions.create(
            model=DEFAULT_MODEL,
            messages=[
                {"role": "system", "content": "Summarize this code/text concisely, highlighting key logic and exports."},
                {"role": "user", "content": content[:4000]} # Limit input
            ],
            max_tokens=max_length
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Summarization failed: {e}")
        return content[:max_length] + "..."

def optimize_python_code(code):
    # Remove comments (simple regex)
    code = re.sub(r'#.*', '', code)
    # Remove empty lines
    code = os.linesep.join([s for s in code.splitlines() if s.strip()])
    return code

def fit_context(file_paths, budget=32000):
    optimized_context = ""
    current_tokens = 0
    
    for path in file_paths:
        if not os.path.exists(path): continue
        
        with open(path, 'r') as f:
            content = f.read()
            
        tokens = count_tokens(content)
        
        if current_tokens + tokens > budget:
            print(f"⚠️ Skipping detailed content for {path} (budget exceeded). Summarizing...")
            summary = summarize_content(content)
            optimized_context += f"\nFile: {path} (Summary)\n{summary}\n"
            current_tokens += count_tokens(summary)
        else:
            optimized_context += f"\nFile: {path}\n{content}\n"
            current_tokens += tokens
            
    return optimized_context

if __name__ == "__main__":
    test_files = ["/Users/user/.gemini/agents.md"] # Example
    print(fit_context(test_files))
