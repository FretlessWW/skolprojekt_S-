import argparse

# Reads shellcode of the file in the "--in" path as bytes and returns the bytestream
def read_shellcode(file_path):
    """Reads a file and return its content as bytes"""
    with open(file_path, "rb") as f:
        data = f.read()
    return data

# Prints out bytes in hex format for a clear repressentation of the original
# and encrypted version of the shellcode when using the program.
def print_bytes_as_hex(data):
    """Writes every byte in hex format"""
    for byte in data:
        print(f"0x{byte:02x}", end=", ") # Prints the data in hex format
    print()

# Encrypts/obfuscates data through XOR operation.
def xor_encrypt(data, xor_key):
    """
    XOR-encrypt(obfuscate) every byte in data with coresponding byte in key.
    If the key is shorter than data - the key loops. 
    """
    result = bytearray() # New "list"(buffer) for encrypted bytes

    # Loops through data and encrypts each byte with the key
    # Modulo loops the keys index when index in data gets bigger than the keys length,
    # so each byte gets xored.
    for i, byte in enumerate(data):
        # Use mod to loop key
        result.append(byte ^ xor_key[i % len(xor_key)])

    return bytes(result)

# Saves file to output designated by user in "--out".
def save_to_file(data, filename):
    """
    Saves bytes to a binary file
    """
    with open(filename, "wb") as f:
        f.write(data)

# Formats the output to python-array, c-array or raw to fit the intended purpose of the shellcode.
def format_output(data, fmt):
    """
    Returns shellcode in preferred format as string
    """
    # Returns a formatted hex string repressentation for usage in python.
    if fmt == 'python':
        formatted = ', '.join(f"0x{b:02x}" for b in data)
        return f"[{formatted}]"

    # Returns a formatted hex string repressentation for usage in C, like in a c loader for example.
    elif fmt == 'c':
        formatted = ', '.join(f"0x{b:02x}" for b in data)
        return f"unsigned char xored_shellcode[] = {{ {formatted} }}"

    else:
        return "" # raw format: no string needed.

    # Manages the "--key" input so its a usable encryption key, or else throws an exception
def parse_key(key_str):
    """
    Parses and validates XOR key input.
    Supports:
        - Hex format: 0x41 or 0x414243
        - Plain string: hello
    """
    if not key_str:
        raise ValueError("XOR key cannot be empty.")

    # Handling hex input
    if key_str.startswith("0x"):
        hex_part = key_str[2:] # fromhex method only takes in the hex numbers, not the "0x".

        if not hex_part: # If no data after "0x", then it is not hex.
            raise ValueError("Hex key '0x' must be followed by hex digits.")

        if len(hex_part) % 2 != 0: # One byte is two hexes, two bytes are four, etc. Can't be uneven
            raise ValueError("Hex key must contain an even number of hex characters.")

        try:
            return bytes.fromhex(hex_part)
        except ValueError: # If hex is invalid even though it's the right format.
            raise ValueError("Invalid hex characters in XOR key.") # It's better to do exception chaining here, but this works as well

    # Plain string
    key_bytes = key_str.encode()

    return key_bytes

# This function defines which command-line arguments the program accepts.
# and explains what each argument means.
def parse_args():
    """
    Uses argparse to read command prompt arguments.
    Returns them as objects (namespaces)
    """
    parser = argparse.ArgumentParser(
        description="XOR-encrypt shellcode from a file"
    )

    # Add arguments:
    parser.add_argument('--in', dest='input_file', required=True,
                        help='Input file with raw shellcode (binary)')
    parser.add_argument('--out', dest='output_file', required=True,
                        help='Output file for encrypted shellcode')
    parser.add_argument('--key', required=True,
                        help='XOR-key, e.g. 0x41')
    parser.add_argument('--format', default='raw', choices=['raw', 'python', 'c'],
                        help='Output-format: raw (default), python, c')

    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()

    # Exception handling of input file if it does not exist or there is a permission issue.
    try:
        shellcode = read_shellcode(args.input_file)
    except FileNotFoundError:
        print("Error: input file does not exist.")
        exit()
    except PermissionError:
        print("Error: No permission to read the input file.")
        exit()

    # Change key to bytes and parse and validates the key thorugh the parse function.
    try:
        key = parse_key(args.key)
    except ValueError as e:
        print(f"Error: {e}")
        exit()

    # Encrypts the shellcode with key.
    encrypted = xor_encrypt(shellcode, key)

    # Shows the original shellcode
    print("Original shellcode:")
    print_bytes_as_hex(shellcode)

    # Shows the encrypted shellcode
    print("\nEncrypted shellcode:")
    print_bytes_as_hex(encrypted)

    # Saves to output file unless. Prints error statement for permission error.
    try:
        save_to_file(encrypted, args.output_file)
    except PermissionError:
        print("Error: No permission to write to the output file.")

    # Prints the formatted shellcode for python or C but not if the format input is "raw".
    if args.format != 'raw':
        print("\nFormatted shellcode:")
        print(format_output(encrypted, args.format))
