from groq import Groq
client = Groq(api_key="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")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": " a good teacher is a good friend."
        }
    ]
)



from groq import groq
client = groq(api_key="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")
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "thought": ""
            "action": ""
            "result": ""
        }    
    ]
)