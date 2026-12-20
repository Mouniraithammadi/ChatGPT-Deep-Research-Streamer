import subprocess

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

# Install requirements from requirements.txt
try:
    subprocess.check_call(["pip", "install", "-r", "requirements.txt"])
    print("Requirements installed successfully.")
    subprocess.check_call(["playwright", "install"])
    subprocess.check_call(["playwright", "install-deps"])
    print("Playwright dependencies installed successfully.")
except subprocess.CalledProcessError as e:
    print(f"Failed to install requirements: {e}")
if __name__ == "__main__":
    from ChatGPTEventStreamer import ChatGPTEventStreamer
    streamer = ChatGPTEventStreamer(headless=False)
    streamer.start_browser(setup=True)
    input("if dont use the already exist profile , please login to the chatgpt , when you finish click on Entre . . .")  # Wait for the browser to load completely
    streamer.close()