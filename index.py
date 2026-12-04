# made by franco(senes.dev)
import os
from pathlib import Path

from dotenv import load_dotenv
from fishaudio import FishAudio
from fishaudio.utils import play, save
from openrouter import OpenRouter

# plan remake
# instead of creating 50 tools for the ai to use we are going to create a mini claude code
# for controling seeing,knowing and touching. it will get a folder called workspace for executing and creating code.
# so yeah idk if it will be easier or harder but it will make it work on every operating system and not only on my solus linux.


load_dotenv()

# clients (separate names so they don't overwrite each other)
tts = FishAudio()  # reads FISH_API_KEY from .env
ai = OpenRouter(
    api_key=os.getenv("apikey"),
    server_url="https://ai.hackclub.com/proxy/v1",
)

# workspace: the ai can only touch files inside this folder
WORKSPACE = Path("workspace").resolve()
WORKSPACE.mkdir(exist_ok=True)


def safe_path(p):
    full = (WORKSPACE / p).resolve()
    if not full.is_relative_to(WORKSPACE):
        raise ValueError(f"{p} is outside the workspace")
    return full


prompt = "Hello World!"


# prompt ai
def ask(message):
    response = ai.chat.send(
        model="qwen/qwen3-32b",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": message},
        ],
        stream=False,
    )

    return response.choices[0].message.content


# voice
def mainvoice():
    # todo: main loop for voice recording and ai response
    pass


def generateaudio(text, output_path="output.mp3"):
    audio = tts.tts.convert(
        text=text,
        reference_id="619981f16f7f4aa5888aa9ee9c03afb3",
        model="s2.1-pro-free",
    )
    save(audio, output_path)

# ai tools
def read(file_path, start_line=1, end_line=None, max_lines=2000):
    # main func
    try:
        print("[+] func read - reading", file_path)
        content = safe_path(file_path).read_text(encoding="utf-8")  # content inside the file
        lines = content.splitlines()
        tot_lines = len(lines)
        start_line = max(1, start_line)
        # check if start_line is past tot_lines
        if tot_lines and start_line > tot_lines:
            raise ValueError(f"start_line {start_line} is past the end of the file ({tot_lines} lines)")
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
            "success": False,
            "data": None,
            "error": str(e),
        }
        return result


def write():
    # todo
    pass


def edit():
    # todo
    pass


def bash():
    # todo
    pass


def glob():
    # todo
    pass


def grep():
    # todo
    pass


def agent():
    # todo
    pass


def userquestion():
    # todo
    pass

