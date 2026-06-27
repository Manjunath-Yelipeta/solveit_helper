from fastcore.tools import *
%cd /usr/local/lib/python3.12/site-packages/claudette
codebase_explore_prompt = """I want to learn how Claudette's tool loop works. Can you please read the documentation at https://claudette.answer.ai/toolloop.html to see how to use it, and then use your tools to investigate the source in the current directory and show me how it's all put together? As you use your tools, detail what you're doing and exactly what you find out along the way."""
cont_prompt1="""That's probably enough detail at this point. Could you give me a detailed explanation of everything you've learned about how this works, please, and suggest some approaches I could use to learn more about it? """
