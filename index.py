import subprocess
import os
from waydotool.window import Window

# tools for ai divided in 3 sections
# see
# stuff like screenshots and everything it needs to see
# know
# stuff like the time zone system specs etc
# touch 
# do actions like open windows click on windows etc.-
# see
# tool screenshot
def screenshot():
    output = os.path.abspath("assets/screenshots/input.png")

    result = subprocess.run(
        ["spectacle", "-b", "-n", "-o", output],
        capture_output=True,
        text=True
    )

    print("saved")
    return output

#Example use
#if __name__ == "__main__":
#    screenshot()

# know

# available windows
def avlwindows():
    windows = Window.search("")

    return [
        {
            "id": window.id,
            "title": window.title,
            "active": window.active
        }
        for window in windows
    ]


#if __name__ == "__main__":
#    for window in avlwindows():
#        print(window)

# touch




