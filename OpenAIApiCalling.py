from openai import OpenAI

# OpenAI API Key

## 

client = OpenAI()

def call_llm(prompt):
    response = client.chat.completions.create(
        model = "gpt-4.1-mini",
        messages = [
            {"role": "user", "content" : prompt}
        ]
    )
    return response.choices[0].message.content


user_input = input("Enter your instruction: ")

print("User Input: ",user_input)

response = call_llm(user_input)
print("=== AI Response ===")
print(response)


