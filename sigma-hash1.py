from base64 import b64encode as enc, b64decode as dec
from os import system
from time import sleep as slp
import sys

def encode(data: str) -> str:
    encoded_bytes = enc(data.encode('utf-8'))
    return encoded_bytes.decode('utf-8')
def decode(data: str) -> str:
    decoded_bytes = dec(data.encode('utf-8'))
    return decoded_bytes.decode('utf-8')

def main_enc(data:str, key:int=1) -> str | ValueError:
    if 1 <= key <= 25:
        for _ in range(key):
            data = encode(data)
    else:
        return ValueError("Key must be between 1 and 25")
    return data
def main_dec(data:str, key:int=1) -> str | ValueError:
    if 1 <= key <= 25:
        for _ in range(key):
            data = decode(data)
    else:
        return ValueError("Key must be between 1 and 25")
    return data

if __name__ == "__main__":
    choice = int(input("[+] Choose any choice from the next and type its number: \n    1. Encode \n    2. Decode \n    3. Exit \n[-] your choice num : ")) or None
    system('cls' if sys.platform == 'win32' else 'clear')
    while choice != 3:
        try:
            if choice == 1:
                data = input("\n[-] Enter text to encode: ")
                key = int(input("[-] Enter key (1-25): ")) or None
                print(f"[=] Encoded text: {main_enc(data, key)}\n")
            elif choice == 2:
                data = input("\n[-] Enter text to decode: ")
                key = int(input("[-] Enter key (1-25): "))
                print(f"[=] Decoded text: {main_dec(data, key)}\n")
            else:
                print("\n[!] Invalid choice. Please try again.")
            input("\nPress Enter to continue...")
            system('cls' if sys.platform == 'win32' else 'clear')
            choice = int(input("[+] Choose any choice from the next and type its number: \n[1] Encode \n[2] Decode \n[3] Exit \n[-] your choice num : ")) or None
            system('cls' if sys.platform == 'win32' else 'clear')
        except:
            print("\n[!] An error occurred. Please try again.\n")
            input("Press Enter to continue...")
            system('cls' if sys.platform == 'win32' else 'clear')
            choice = int(input("[+] Choose any choice from the next and type its number: \n[1] Encode \n[2] Decode \n[3] Exit \n[-] your choice num : ")) or None
            system('cls' if sys.platform == 'win32' else 'clear')
    print("\n[!] Exiting ...")
    slp(1)