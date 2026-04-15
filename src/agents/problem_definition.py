import aisuite as ai

client = ai.Client()

def problem_chat(question: str, model: str = "openai:gpt-5.1", return_messages: bool = False) -> str:

    # Add the user prompt to the messages list
    messages = [{"role": "user", "content": question}] 

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=1
    )

    content = response.choices[0].message.content
    
    return (content, messages) if return_messages else content  