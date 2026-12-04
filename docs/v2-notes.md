# v2 notes: tool-calling agent

## What changed from v1
- LLM: v1 used local LLM which was qwen2.5:7b now v2 uses gemini-4-hydrogen via the Gemini API. 
- Embeddings: nomic-embed-text remains the same from ollama cause the data is in chroma and it need not to be messed up with.
- API = Application Programming Interface: The way my code sends a request to Gemini's servers and gets the reply back

## Tool declaration (the 4 fields)
- type:        The type of calling (function)
- name:        The name of the function the model uses to ask for the function.
- description: The model reads the description as it cannot run the code itself decriptions helps it to navigat what function is used for which problem.
- parameters:  This describes the nature of variable that will be used in the functions, Required tells what the function will be needing to run the task.

## The tool-calling loop (4 steps)
1. The user send the question and the list of the tools to the model. the model gets the tool descriptions, never the functions themselves
2. Model decides whether it has the answer or it needs to call a function.
3. My loop runs it when the model asks and give back the answer to the model.
4. The model then writes the final answer using the answer(s) provided by function calls.

## Key code ideas
- available_functions: Maps the tool name, the real python function.
  
- **step.arguments: step.arguments is the dict {"a": 10, "b": 100}; ** unpacks it into add(a=10, b=100). No list involved.

  
- previous_interaction_id: It links the new request to the previous turn, so the model remembers its own function call when the result comes back. Like replying in the same chat thread instead of starting a new one.

  
- Why the while loop stops: when there is no function call it means that the model has the answer and it doesnt need to call anything else to formulate the final output.

## Things I learned / watch out for
- The model never runs my code: The code runs it once called.
- A buggy tool: If the function itself gives out a rubbish answer it will spoil the final output that the model makes.
- Keys: Lives in .env, which .gitignore keeps off GitHub. Anyone with the key could use my quota.

## Next
- add() gets replaced by search_papers(), a tool that searches my Chroma DB.
  