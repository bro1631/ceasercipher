def caesar_cipher(text, shift, mode='encrypt'):
    """
    Encrypts or decrypts text using the Caesar Cipher algorithm.
    
    Args:
        text (str): The message to process.
        shift (int): The number of positions to shift.
        mode (str): 'encrypt' or 'decrypt'.
        
    Returns:
        str: The processed message.
    """
    result = ""
    
    # If decrypting, we simply reverse the shift direction
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        # Check if character is a letter
        if char.isalpha():
            # Determine if it's uppercase or lowercase to set the starting ASCII value
            # 'A' is 65, 'a' is 97
            start = ord('A') if char.isupper() else ord('a')
            
            # Perform the shift
            # 1. Convert char to 0-25 range: (ord(char) - start)
            # 2. Add shift
            # 3. Modulo 26 to wrap around (z -> a)
            # 4. Convert back to ASCII: + start
            shifted_char = chr((ord(char) - start + shift) % 26 + start)
            result += shifted_char
        else:
            # If it's not a letter (space, number, punctuation), leave it alone
            result += char
            
    return result


def main():
    print("=" * 50)
    print("         CAESAR CIPHER TOOL")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("  [E] Encrypt a message")
        print("  [D] Decrypt a message")
        print("  [Q] Quit")
        
        choice = input("\nEnter your choice: ").upper().strip()
        
        if choice == 'Q':
            print("\nThank you for using Caesar Cipher Tool. Goodbye!")
            break
        elif choice in ['E', 'D']:
            message = input("Enter your message: ")
            
            # Input validation for the shift value
            while True:
                try:
                    shift = int(input("Enter shift value (1-25): "))
                    if shift < 1:
                        print("Shift must be at least 1. Try again.")
                        continue
                    break
                except ValueError:
                    print("Invalid input. Please enter a whole number.")
            
            mode = 'encrypt' if choice == 'E' else 'decrypt'
            output = caesar_cipher(message, shift, mode)
            
            print(f"\n{'Encrypted' if choice == 'E' else 'Decrypted'} message: {output}")
        else:
            print("Invalid choice. Please enter E, D, or Q.")


if __name__ == "__main__":
    main()
