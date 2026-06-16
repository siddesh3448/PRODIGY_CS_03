"""
Password Complexity Checker Application
=======================================
This is the main entry point for the Password Complexity Checker.
It handles user input securely, coordinates password evaluation using the password_checker module,
and formats the diagnostic output with color-coded severity levels.
"""

import os
import sys
from getpass import getpass
from colorama import Fore, Style, init

# Ensure the 'src' directory is in the import path

try:
    from src.password_checker import (
    check_length,
    check_uppercase,
    check_lowercase,
    check_numbers,
    check_special,
    calculate_strength,
    generate_feedback
)
except ImportError as err:
    print(f"Error: Failed to import password checker module. Details: {err}")
    sys.exit(1)

# Initialize colorama and configure to auto-reset styles after each print
init(autoreset=True)

# Color configurations based on password strength rating
RATING_COLORS = {
    "WEAK": Fore.RED + Style.BRIGHT,
    "MODERATE": Fore.YELLOW + Style.BRIGHT,
    "STRONG": Fore.GREEN + Style.BRIGHT,
    "VERY STRONG": Fore.CYAN + Style.BRIGHT
}

def display_banner():
    """Prints the professional internship project banner."""
    banner = f"""
{Fore.CYAN}============================================================

      PRODIGY INFO TECH - CYBER SECURITY INTERNSHIP

      Task PRODIGY_CS_03:
      Password Complexity Checker

============================================================{Style.RESET_ALL}"""
    print(banner)

def main():
    """Main program execution loop."""
    display_banner()
    
    while True:
        try:
            print("\nEnter a password to evaluate its strength.")
            print(f"({Fore.LIGHTBLACK_EX}Note: Input will be masked / hidden while typing for security{Style.RESET_ALL})")
            
            # Use getpass to securely read the password without echoing it on terminal
            password = getpass("Enter password: ")
            
            if not password:
                print(f"{Fore.RED}Error: Password cannot be empty. Please try again.{Style.RESET_ALL}")
                continue
            
            # Analyze complexity parameters
            length = check_length(password)
            has_upper = check_uppercase(password)
            has_lower = check_lowercase(password)
            has_num = check_numbers(password)
            has_special = check_special(password)
            
            # Calculate overall score and rating
            score, rating = calculate_strength(password)
            
            # Generate actionable feedback
            suggestions = generate_feedback(password, score, rating)
            
            # Print detailed complexity report
            print(f"\n==================================================\n")
            print(f"{Style.BRIGHT}PASSWORD COMPLEXITY CHECKER{Style.RESET_ALL}\n")
            print(f"==================================================\n")
            
            print(f"Password Length : {length}")
            print(f"Uppercase       : {'Yes' if has_upper else 'No'}")
            print(f"Lowercase       : {'Yes' if has_lower else 'No'}")
            print(f"Numbers         : {'Yes' if has_num else 'No'}")
            print(f"Special Chars   : {'Yes' if has_special else 'No'}")
            print(f"Strength Score  : {score}/5")
            
            # Apply task-specific colorama formatting to the rating
            colored_rating = RATING_COLORS.get(rating, Fore.WHITE) + rating + Style.RESET_ALL
            print(f"Password Rating : {colored_rating}")
            
            print(f"\n==================================================")
            
            # Display improvements list if password is less than VERY STRONG
            if suggestions:
                print(f"\n{Fore.YELLOW}{Style.BRIGHT}Suggestions to improve your password:{Style.RESET_ALL}")
                for index, suggestion in enumerate(suggestions, 1):
                    print(f"  {index}. {suggestion}")
            else:
                print(f"\n{Fore.GREEN}{Style.BRIGHT}Excellent! Your password meets all security criteria and has no repeating patterns.{Style.RESET_ALL}")
            
            # Option to continue check
            print()
            try:
                choice = input("Would you like to check another password? (y/n): ").strip().lower()
                if choice not in ('y', 'yes'):
                    print(f"\n{Fore.CYAN}Exiting Password Complexity Checker. Stay secure!{Style.RESET_ALL}")
                    break
            except (KeyboardInterrupt, EOFError):
                print(f"\n\n{Fore.CYAN}Exiting Password Complexity Checker. Stay secure!{Style.RESET_ALL}")
                break
                
        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}Program interrupted by user. Exiting...{Style.RESET_ALL}")
            sys.exit(0)
        except Exception as error:
            print(f"\n{Fore.RED}An error occurred during evaluation: {error}{Style.RESET_ALL}")
            sys.exit(1)

if __name__ == "__main__":
    main()
