# friendly_helper.py
# Open source assistive robot control script
# Designed for helping people with disabilities
# Author: OpenAI + Fulvio (customized)

class FriendlyHelper:
    def __init__(self):
        self.state = "idle"

    def greet(self):
        print("Hello! How can I assist you today?")

    def help_move(self):
        print("I will help you move safely.")

    def help_dress(self):
        print("Let's start with dressing. I'll assist you step by step.")

    def help_undress(self):
        print("Let's carefully help you undress.")

    def bring_water(self):
        print("Here is some water for you.")

    def bring_food(self):
        print("Here is some food for you.")

    def listen_command(self, command):
        command = command.lower()
        if "move" in command:
            self.help_move()
        elif "dress" in command:
            self.help_dress()
        elif "undress" in command:
            self.help_undress()
        elif "water" in command:
            self.bring_water()
        elif "food" in command:
            self.bring_food()
        else:
            print("Sorry, I didn't understand that. Can you please repeat?")

if __name__ == "__main__":
    helper = FriendlyHelper()
    helper.greet()
    while True:
        cmd = input("Command: ")
        if cmd.lower() in ["exit", "quit"]:
            print("Goodbye! Stay safe!")
            break
        helper.listen_command(cmd)
