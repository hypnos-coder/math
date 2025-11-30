import string
import time

# Define the alphabet for the Caesar cipher (26 possible keys)
ALPHABET = string.ascii_uppercase

def encrypt_caesar(plaintext, key):
    """Encrypts plaintext using the Caesar cipher."""
    ciphertext = ""
    for char in plaintext.upper():
        if char in ALPHABET:
            # Shift the index by the key (modulo 26)
            original_index = ALPHABET.index(char)
            shifted_index = (original_index + key) % 26
            ciphertext += ALPHABET[shifted_index]
        else:
            ciphertext += char # Keep spaces and punctuation
    return ciphertext

def decrypt_caesar(ciphertext, key):
    """Decrypts ciphertext using the Caesar cipher."""
    # Decryption is simply encryption with the inverse key (26 - key)
    decryption_key = 26 - key
    return encrypt_caesar(ciphertext, decryption_key)

def brute_force_attack(ciphertext, target_phrase=None):
    """
    Performs an exhaustive key search (brute force) on the Caesar cipher.
    This function simulates the speed and efficiency of modern computation
    against a cryptosystem with a small key space (26 keys).
    """
    print(f"--- Starting Brute-Force Attack on Ciphertext (Key Space: 26) ---")
    start_time = time.time()
    successful_decryptions = []
    # Iterate through all 26 possible keys (0 to 25)
    for key in range(26):
        attempted_plaintext = decrypt_caesar(ciphertext, key)
        
        # Check for a successful decryption using a keyword or phrase
        # This simulates the human step of checking for readability
        if target_phrase and target_phrase.upper() in attempted_plaintext:
            successful_decryptions.append((key, attempted_plaintext))
            # In a research context, we often stop once the key is found
            end_time = time.time()
            elapsed = (end_time - start_time) * 1000  # Convert to milliseconds
            print(f"\n[!] Success in {elapsed:.4f} ms.")
            print(f"Key found: {key}")
            print(f"Plaintext: {attempted_plaintext}")
            return successful_decryptions

        # Print partial results to show the attempt process
        if key % 5 == 0:
             print(f"Trial Key {key:02}: {attempted_plaintext[:20]}...")
             
    end_time = time.time()
    elapsed = (end_time - start_time) * 1000 # Convert to milliseconds
    print(f"\n--- Attack Complete in {elapsed:.4f} ms ---")
    return successful_decryptions

# --- Demonstration ---
# 1. Define the secret key and plaintext
SECRET_KEY = 15 
ORIGINAL_PLAINTEXT = "THEORETICAL CRYPTANALYSIS LED TO THE COLOSSUS"
# 2. Encrypt the message
CIPHERTEXT = encrypt_caesar(ORIGINAL_PLAINTEXT, SECRET_KEY)
print(f"Original Text: {ORIGINAL_PLAINTEXT}")
print(f"Ciphertext:    {CIPHERTEXT}")
print(f"Secret Key:    {SECRET_KEY}\n")
# 3. Perform the attack, using a known word "COLOSSUS" as the success criteria
print("Commencing Brute Force...")
brute_force_attack(CIPHERTEXT, target_phrase="COLOSSUS")

