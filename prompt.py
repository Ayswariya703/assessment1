from groq import Groq
client = Groq(api_key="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")
response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": " write a python function that returns a dynamic values upto n ."}
        ]
    )
print( response.choices[0].message.content )



from groq import Groq
client = Groq(api_key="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")
message = json.loads(json_data)
response = client.chat.completions.createI(
    model="llama-3.3-70b-versatile",
    message=[
        {"role": "user", "content": "append(),"}
    ]
)
print( response.choices[0].message.content)    


