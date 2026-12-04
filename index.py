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
        lines = content.splitlines() 
        tot_lines = len(lines)
        start_line = max(1, start_line)
        # check if start_line is past tot_lines
        if tot_lines and start_line > tot_lines:
            raise ValueError(f"the start line is past the end of the total lines.")
        # auto fill endline
        if end_line is None or end_line > tot_lines:
            end_line = tot_lines
        
        end_line = min(end_line, start_line + max_lines - 1)

        selected = lines[start_line - 1:end_line]

        result = {
            "success": True,
            "data": {
                "file_path": str(file_path),
                "content": "\n".join(selected),
                "total_lines": tot_lines,
                "start_line": start_line,
                "end_line": end_line,
                "truncated": end_line < tot_lines,
            },
            "error": None,
        }
        return result
    except Exception as e:
        result = {
            "success": None,
            "data": None,
            "error": e,
        }
        return e


print(read("examples/text.txt"))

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



