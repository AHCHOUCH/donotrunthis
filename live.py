# Convert a string to Alt code sequences (Windows CP1252) as a list

def text_to_alt_codes(text):
    codes = []
    for ch in text:
        try:
            code = ch.encode('cp1252')[0]  # Get CP1252 byte
            codes.append(code)
        except UnicodeEncodeError:
            codes.append(f"[unencodable:{ch}]")
    return codes

# Example usage
user_input = input("Enter text: ")
alt_codes = text_to_alt_codes(user_input)
print("Alt code array:")
print(alt_codes)
