# made by franco(senes.dev)
import os
from openrouter import OpenRouter
from dotenv import load_dotenv
from pathlib import Path
# plan remake
# instead of creating 50 tools for the ai to use we are going to create a mini claude code
# for controling seeing,knowing and touching. it will get a folder called workspace for executing and creating code.
# so yeah idk if it will be easier or harder but it will make it work on every operating system and not only on my solus linux.


load_dotenv()

apikey = os.getenv("apikey")

client = OpenRouter(
    api_key=apikey,
    server_url="https://ai.hackclub.com/proxy/v1",
)

prompt="Hello World!"
print("Api Key")
print(apikey)
# prompt ai
def ask(message):
    response = client.chat.send(
        model="qwen/qwen3-32b",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": message}
        ],
        stream=False,
    )

    return response.choices[0].message.content

# print(ask("i want doritos"))

# ai tools
def read(file_path, start_line=1, end_line=None, max_lines=2000):
    # main func
    try:
        print("[+] func read - reading", file_path)
        content = Path(file_path).read_text(encoding="utf-8") # content inside the file
        return content
    except Exception as e:
        print("[-] func read - error", e)
        return e



print(read("examples/dummy.htm"))

def write():
    #todo
    pass
def edit():
    #todo
    pass
def bash():
    #todo
    pass
def glob():
    #todo
    pass
def grep():
    #todo
    pass
def agent():
    #todo
    pass
def userquestion():
    #todo
    pass



