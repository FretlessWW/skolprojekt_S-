# XOR Shellcode Encryptor

A Python-based CLI-tool for encrypting shellcode as a part of a pentest or red team chain.

This tool is designed to take raw shellcode and encrypt it with a key of the users choice (like in hex format or string for example). Then it is exported as a raw binary data, Python array or C-array per users choice.

No external dependencies needed

---

# Features

- Reads raw binary shellcode from a file
- XOR-encrypts shellcode with a user-supplied key
- Loops the key if its shorter than the shellcode
- Outputs encrypted shellcode to a file
- Optional formatted output for:
    - Python
    - C
- Basic error handling for file access and permissions

---

# How To Use

The script is run from the command line using Python.

python xorcrypt.py --in INPUT --out OUTPUT --key KEY --format FORMAT

---

## Example Commands

Encrypt shellcode using a single-byte hex key:

    python xorcrypt.py --in raw.bin --out encrypted.bin --key 0x41

Encrypt shellcode using a text key and display Python-formatted output:

    python xorcrypt.py --in raw.bin --out encrypted.bin --key secret --format python

Encrypt shellcode and display C-formatted output:

    python xorcrypt.py --in raw.bin --out encrypted.bin --key 0x41 --format c

---

## Output Formats

- Raw (default)

Encrypted shellcode is written directly to the output file as binary data.
No formatted output is printed to the terminal.

Example output:
        
        Original shellcode:
        0x90, 0x90, 0xcc, 

        Encrypted shellcode:
        0xd1, 0xd1, 0x8d, 



- Python
Displays the encrypted shellcode as a Python-style byte list:

Example output:
    
    Original shellcode:
    0x90, 0x90, 0xcc, 

    Encrypted shellcode:
    0xd1, 0xd1, 0x8d, 

    Formatted shellcode:
    [0xd1, 0xd1, 0x8d]

- C
Displays the encrypted shellcode as a C-style byte array:

Example output:
    
    Original shellcode:
    0x90, 0x90, 0xcc, 

    Encrypted shellcode:
    0xd1, 0xd1, 0x8d, 

    Formatted shellcode:
    unsigned char xored_shellcode[] = { 0xd1, 0xd1, 0x8d }
