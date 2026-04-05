import time
import random

class FacebookBot:
    def __init__(self, account):
        self.account = account

    def login(self):
        print(f"[+] Logging in account: {self.account}")
        time.sleep(random.randint(2, 5))

    def auto_like(self):
        print("[+] Auto liking posts...")
        time.sleep(random.randint(1, 3))

    def auto_comment(self):
        comments = ["Nice post!", "Great!", "Awesome!", "Love this!"]
        comment = random.choice(comments)
        print(f"[+] Commenting: {comment}")
        time.sleep(random.randint(1, 3))

    def auto_message(self, user):
        print(f"[+] Sending message to {user}")
        time.sleep(random.randint(1, 2))

    def run(self):
        self.login()
        self.auto_like()
        self.auto_comment()
        self.auto_message("target_user")


if __name__ == "__main__":
    bot = FacebookBot("sample_account")
    bot.run()
