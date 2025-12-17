import re
import sys
import time
import math
from colorama import init, Fore, Style

init(autoreset=True)

MIN_PASS_LENGTH = 8
SPECIAL_CHARACTERS = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"


class PSC_Tool:
    def __init__(self):
        self.password = ""

    def get_password_from_user(self):
        self.password = input(
            Fore.CYAN + "Enter the password that you'd like to test: ")

    def _not_common(self):
        try:
            with open("top-100.txt.txt", 'r') as file:
                lines = file.readlines()
                stripped_lines = [line.strip() for line in lines]

                return self.password not in stripped_lines
        except FileNotFoundError as e:
            print(e)
            sys.exit(0)

    def estimate_cracking_time(self):

        charset_size = 0
        if re.search(r'[a-z]', self.password):
            charset_size += 26
        if re.search(r'[A-Z]', self.password):
            charset_size += 26
        if re.search(r'\d', self.password):
            charset_size += 10
        if re.search(r'[^a-zA-Z\d\s]', self.password):
            charset_size += 32

        # Calcucate the entropy of the calculation:
        entropy = len(self.password) * math.log2(charset_size)

        # Estimate the number of guesses needed to crack the password
        num_guesses = 2 ** entropy

        # Define the attack rate (guesses per second)
        offline_fast_attack_rate = 10**10  # 10 billion guesses per second
        offline_slow_attack_rate = 10**6   # 10 thousand guesses per second
        online_attack_rate = 10**3        # 1 thousand guesses per second

        # Time to crack calculations
        offline_fast_time = num_guesses / offline_fast_attack_rate
        offline_slow_time = num_guesses / offline_slow_attack_rate
        online_time = num_guesses / online_attack_rate

        # Convert times to human-readable format
        def convert_time(seconds):
            years = seconds // (365 * 24 * 3600)
            seconds %= (365 * 24 * 3600)
            days = seconds // (24 * 3600)
            seconds %= (24 * 3600)
            hours = seconds // 3600
            seconds %= 3600
            minutes = seconds // 60
            seconds %= 60
            return years, days, hours, minutes, seconds

        offline_fast_time_converted = convert_time(offline_fast_time)
        offline_slow_time_converted = convert_time(offline_slow_time)
        online_time_converted = convert_time(online_time)

        def format_time(t):
            years, days, hours, minutes, seconds = t
            return f"{int(years)} years, {int(days)} days, {int(hours)} hours, {int(minutes)} minutes, {int(seconds)} seconds"

        print(
            Fore.GREEN + f"Estimated cracking time (offline fast attack): {format_time(offline_fast_time_converted)}")
        print(
            Fore.GREEN + f"Estimated cracking time (offline slow attack): {format_time(offline_slow_time_converted)}")
        print(
            Fore.GREEN + f"Estimated cracking time (online attack): {format_time(online_time_converted)}")

    def validate_password(self):
        while True:
            self.get_password_from_user()

            if self.password.strip() == "":
                print(Fore.RED + "Password cannot be empty.Please try again.")
                continue

            if len(self.password) < MIN_PASS_LENGTH:
                print(Fore.RED + "The password must be minimum 8 characters")
                continue

            has_numbers = bool(re.search(r'\d', self.password))
            has_lowercase = bool(re.search(r'[a-z]', self.password))
            has_uppercase = bool(re.search(r'[A-Z]', self.password))
            has_special = bool(re.search(r'[^a-zA-Z\d\s]', self.password))
            strength = "Weak"

            if len(self.password) >= MIN_PASS_LENGTH:
                if has_lowercase and has_uppercase and has_numbers and has_special:
                    strength = "Strong"
                elif (has_lowercase and has_uppercase) and has_numbers:
                    strength = "Moderate"
                else:
                    strength = "Weak"
            else:
                strength = "Weak"
            print(Fore.GREEN + f"Password Strength: {strength}")

    def print_welcome_message(self):
        welcome_text = Fore.BLUE + Style.BRIGHT + r"""
      ___________________________________________________
     |                                                   |
     |         Welcome to the Password Checker ©         |
     |___________________________________________________|
"""
        ascii_art = Fore.MAGENTA + Style.BRIGHT + r"""
  _____   _____  _____ _______  ____   ____  _      
 |  __ \ / ____|/ ____|__   __|/ __ \ / __ \| |     
 | |__) | (___ | |       | |  | |  | | |  | | |     
 |  ___/ \___ \| |       | |  | |  | | |  | | |     
 | |     ____) | |____   | |  | |__| | |__| | |____ 
 |_|    |_____/ \_____|  |_|   \____/ \____/|______|
"""

        print(welcome_text)
        print(ascii_art)
        time.sleep(2)  # Pause for 2 seconds before proceeding


def main():
    checker = PSC_Tool()

    try:
        checker.print_welcome_message()
        checker.validate_password()
        checker.estimate_cracking_time()

    except KeyboardInterrupt:
        print('\nKeyboard interruption detected. Closing script ...')
        sys.exit(0)


if __name__ == "__main__":
    main()
