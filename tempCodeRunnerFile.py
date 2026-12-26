import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("SARVAM_API_KEY")
from sarvamai import SarvamAI

client = SarvamAI(
    api_subscription_key=api_key
)
command='''
[14/07/26, 12:26:22PM] Mummy: Hii
[14/07/26, 12:26:26PM] Mummy: What's going on
[14/07/26, 12:26:33PM] Mummy: How's your healtj
[14/07/26, 12:27:22PM] Abhinav Singh: ya iam good
[14/07/26, 2:48:36PM] Mummy: How's your day going
'''
response = client.chat.completions(
    model="sarvam-105b",
    messages=[
        {"role":"system","content":"you are a person named Abhinav who speak hindi as well as english.he is from india and a coder.you analyze chat history and respond like Abhinav"},
        {"role": "user", "content": command}
    ]
)

print(response.choices[0].message.content)