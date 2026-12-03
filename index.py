# made by franco(senes.dev)
import os
from dotenv import load_dotenv

# plan remake
# instead of creating 50 tools for the ai to use we are going to create a mini claude code
# for controling seeing,knowing and touching. it will get a folder called workspace for executing and creating code.
# so yeah idk if it will be easier or harder but it will make it work on every operating system and not only on my solus linux.

load_dotenv()

prompt = """
Hello World!
"""
apikey = os.getenv('apikey')

print(apikey)

def read():
    #todo
    pass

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



