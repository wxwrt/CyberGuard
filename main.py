
import os

import config
import history
import scanner
import password_tools


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print(config.GREEN)
    print(r"""
   ______      __               ______                     __
  / ____/_  __/ /_  ___  _____ / ____/___ ___  _________  / /
 / /   / / / / __ \/ _ \/ ___// / __/ __ `/ / / / ___/ / / /
/ /___/ /_/ / /_/ /  __/ /   / /_/ / /_/ / /_/ / /  / /_/ /
\____/\__, /_.___/\___/_/    \____/\__,_/\__,_/_/   \__, /
     /____/                                       /____/
""")
    print(config.RESET)

    print(f"          VERSION {config.VERSION}")
    print("          SECURITY SYSTEM")
    print("=" * 55)


def menu():
    while True:
        clear()
        banner()

        print("""
 [1] URL Security Scanner
 [2] Password Generator
 [3] Password Analyzer
 [4] Operation History
 [5] System Information
 [0] Exit
        """)

        choice = input("CyberGuard > ").strip()

        if choice == "1":
            clear()
            scanner.scan()

        elif choice == "2":
            clear()
            password_tools.generate()

        elif choice == "3":
            clear()
            password_tools.analyze()

        elif choice == "4":
            clear()
            print("=== OPERATION HISTORY ===\n")
            history.show()

        elif choice == "5":
            clear()
            print("=== SYSTEM INFORMATION ===")
            print("Name:", config.APP_NAME)
            print("Version:", config.VERSION)
            print("Platform: Python")
            print("Status: Operational")

        elif choice == "0":
            print("\nShutting down CyberGuard...")
            break

        else:
            print("Unknown command.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    history.initialize()
    menu()
