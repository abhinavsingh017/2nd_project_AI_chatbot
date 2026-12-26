import pyautogui
import pyperclip
import time
import platform
from sarvamai import SarvamAI

client = SarvamAI(
    api_subscription_key="sk_7uoie53s_jOu98uIe7xV9oST97havSBOg"
)

# Give yourself time to switch to the target windowc
time.sleep(3)

 # Step 1: Click at (289, 905)
pyautogui.click(284, 901)
time.sleep(0.5)


while True:

    # Step 2: Drag to select text
    pyautogui.moveTo(440, 93, duration=0.2)
    pyautogui.dragTo(1449, 798, duration=1, button='left')
    time.sleep(0.5)

    # Step 3: Copy selected text
    if platform.system() == "Darwin":  # macOS
        pyautogui.hotkey('command', 'c')
    else:  # Windows/Linux
        pyautogui.hotkey('ctrl', 'c')
    pyautogui.click(1089,440)   #for disselect our copied text..

    time.sleep(0.5)

    # Step 4: Read clipboard
    copied_text = pyperclip.paste()

    print("Copied text:")
    print(copied_text)

    def get_last_sender(chat):
        lines = [line for line in chat.strip().split("\n") if line.strip()]

        if not lines:
            return None

        last_line = lines[-1]

        # Extract sender name
        sender = last_line.split("] ", 1)[1].split(":", 1)[0]
        return sender

    sender = get_last_sender(copied_text)

    print("Last sender:", sender)

    # Only reply if the last message is from Mummy
    if sender != "  ":
        print("Last message is not from muskan. Exiting...")
        time.sleep(5)
        continue

        

    response = client.chat.completions(
        model="sarvam-105b",
        messages=[
            {"role":"system","content":"you are a person named Abhinav who speak hindi as well as english.you are from india and a coder.you analyze chat history and respond just like Abhinav would.also reply should be like next response as Abhinav.try to give a short reply"},
            {"role": "user", "content": copied_text}
        ]
    )

    reply=response.choices[0].message.content
    print("reply;")
    print(reply)

    # Step 6: Copy reply to clipboard
    pyperclip.copy(reply)
    time.sleep(0.3)

    # Step 7: Click the message box
    pyautogui.click(621, 839)
    time.sleep(0.2)

    # Step 8: Paste the reply
    if platform.system() == "Darwin":
        pyautogui.hotkey("command", "v")
    else:
        pyautogui.hotkey("ctrl", "v")

    time.sleep(0.2)

    # Step 9: Send the message
    pyautogui.click(1447, 838)
    time.sleep(5)
