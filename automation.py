from time import sleep
import random

def simulate_human_behavior():
    actions = ["scroll", "click", "pause"]
    action = random.choice(actions)

    if action == "scroll":
        print("Scrolling feed...")
    elif action == "click":
        print("Clicking random post...")
    else:
        print("Idle...")

    sleep(random.uniform(1, 3))


def run_session():
    print("Starting automation session...")
    for _ in range(5):
        simulate_human_behavior()

    print("Session completed.")


if __name__ == "__main__":
    run_session()
