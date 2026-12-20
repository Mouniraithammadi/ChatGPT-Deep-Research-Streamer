





from playwright.sync_api import sync_playwright, TimeoutError
import time

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper
def log(*args):
    text = " ".join(map(str, args))
    with open("log.txt", "a") as f:
        f.write(text + "\n")
        f.flush()
        print(text)
class ChatGPTEventStreamer:
    def __init__(self, headless=False):
        self.headless = headless
        self.playwright = None
        self.page = None
        self._seen_message = ""
        self._seen_activity = ""
        self._resources = set()
        self.messages = []
        self.stream = []
    def _enable_chat_features(self):
        try:
            self.page.wait_for_selector(
                'button[data-testid="composer-button-deep-research"]',
                timeout=5000
            ).click()
        except:
            print("Deep research button not found or already enabled")
    def start_browser(self , setup=False):
        self.playwright = sync_playwright().start()
        browser = self.playwright.firefox.launch_persistent_context(
            "openai_profile",
            headless=self.headless,
            accept_downloads=True,
            java_script_enabled=True
        )
        self.page = browser.new_page()
        browser.pages[0].close()
        self.page.goto("https://chatgpt.com/", wait_until="domcontentloaded")
        # give the page plenty of time to load
        if not setup:
            self.page.wait_for_selector("#prompt-textarea", timeout=20000)
            self._enable_chat_features()

    def send_main_message(self, text):
        """Send (or re-send) your main prompt, then ensure streaming starts."""
        self.page.fill("#prompt-textarea", text)
        self.page.click("#composer-submit-button")

        # wait longer for the "Stop streaming" to appear
        try:
            self.page.wait_for_selector('button[aria-label="Stop streaming"]', timeout=10000)
        except TimeoutError:
            # no stream yet → trigger the deep-search flow
            self.page.fill("#prompt-textarea", "start searching")
            self.page.click("#composer-submit-button")
            # now wait *a lot* for streaming
            self.page.wait_for_selector('button[aria-label="Stop streaming"]', timeout=120000)

    def stream_events(self):
        """Aggregate and yield *only* new bits of message, activity & resources."""
        while self.page.is_visible('button[aria-label="Stop streaming"]') or self.page.is_visible("div.relative > button.bg-token-main-surface-primary"):
            snapshot = {}
            # 1) main reply
            arts = self.page.query_selector_all("article")
            if arts:
                full = arts[-1].text_content().strip().replace("\n", " ")
                new_msg = full.replace(self._seen_message, "", 1)
                if new_msg:
                    self._seen_message += new_msg
                    snapshot["message"] = self.get_new_article_text( new_msg)

            # 2) activity fly-out
            flyout = self.page.query_selector('section[data-testid="screen-threadFlyOut"]')
            if flyout:
                act = flyout.text_content().strip().replace("\n", " ")
                new_act = act.replace(self._seen_activity, "", 1)
                if new_act:
                    self._seen_activity += new_act
                    snapshot["activity"] = self.get_new_activity_text( new_act)
                # resources inside flyout
                for a in flyout.query_selector_all("a"):
                    href = a.get_attribute("href")
                    if href and href not in self._resources:
                        self._resources.add(href)
                        snapshot.setdefault("resources", []).append(href)
            else:
                # only click the “thinking/activity” button if the flyout isn’t already open
                if self.page.is_visible("div.relative > button.bg-token-main-surface-primary"):
                    self.page.click("div.relative > button.bg-token-main-surface-primary")

            if snapshot:
                yield snapshot

            time.sleep(1)  # slower polling to give the engine breathing room

        # final tail-end check once streaming stops
        arts = self.page.query_selector_all("article")
        if arts:
            final = arts[-1].text_content().strip().replace("\n", " ")
            if final != self._seen_message:
                tail = final.replace(self._seen_message, "", 1)
                yield {"message": self.get_new_article_text(tail)}
    def get_new_activity_text(self, text):
        new_text = text
        for line in self.stream:
            if line in new_text:
                new_text = new_text.replace(line, "")
        if new_text.strip():
            self.stream.append(new_text.strip())
            return new_text.strip()
        return ""

    def get_new_article_text(self, text):
        new_text = text.strip()
        for line in self.messages:
            if line in new_text:
                new_text = new_text.replace(line, "")
        if new_text.strip():
            self.messages.append(new_text.strip())
            return new_text.strip()
        return ""
    def chat(self, msg):
        """
        Send `msg` into ChatGPT, collect *all* streaming events,
        and return them in a list. Useful for follow-ups.
        """
        events = []
        try:
            self.send_main_message(msg)
            for ev in self.stream_events():
                events.append(ev)
                if "message"   in ev: log("▶ MESSAGE:",   ev["message"])
                if "activity"  in ev: log("⚙ ACTIVITY:",  ev["activity"])
                if "resources" in ev: log("🔗 LINKS:",     ev["resources"])
            return events
        except Exception as e:
            print("Error during chat():", e)
            return []

    def close(self):
        if self.page:
            self.page.close()
        if self.playwright:
            self.playwright.stop()

msg = """Please begin searching now for the most detailed, up-to-date guides, templates, and best practices for writing a high-quality Projet de Fin d’Études (PFE) report in engineering or technical fields. I need:

• A professional structure covering:  
  – Abstract  
  – Introduction  
  – Literature Review  
  – Methodology  
  – Results  
  – Discussion  
  – Conclusion  
  – References  
  – Appendices  

• Advice on academic writing style, formatting tips, and common pitfalls.  
• Examples or ready-to-use templates if available.  
• Sources from reputable universities, engineering schools, or professional associations.  
• Recent publications (last 3–5 years), in English, French, or both.  
• Coverage that’s either general across technical disciplines or tailored to mechanical, electrical, or computer science fields—whichever yields the best quality resources.

Begin immediately; do not ask for further details."""
if __name__ == "__main__":
    streamer = ChatGPTEventStreamer(headless=True)
    streamer.start_browser()
    # streamer.page.screenshot(path="screenshot0.png")
    # input("Press Enter to continue...")
    # first round
    events = streamer.chat(msg)
    # if ChatGPT asks “Could you clarify…?”, just call chat() again:
    while msg!="exit":
        more = streamer.chat(input("reply: "))

    streamer.close()
