import ollama

def call_local_llm(prompt):

    # response = ollama.chat(
    #     model="llama3.2",
    #     messages=[
    #         {"role": "user", "content": prompt}
    #     ],
    # )
    # return response["message"]["content"]
    response = ollama.generate(
        model = "llama3.2",
        prompt = prompt
    )
    return response["response"]

user_input = input("Enter your instruction: ")

print("User Input: ",user_input)

response = call_local_llm(user_input)
print("=== AI Response ===")
print(response)
