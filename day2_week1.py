Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> 
... import sys
... import platform
... import subprocess
... 
... print("===== DAY 2: ENVIRONMENT CHECK =====")
... 
... print("\nPython Information")
... print("Python Version:", sys.version)
... print("Python Executable:", sys.executable)
... 
... print("\nSystem Information")
... print("Operating System:", platform.system())
... print("Machine:", platform.machine())
... 
... print("\nGit Information")
... 
... try:
...     result = subprocess.run(
...         ["git", "--version"],
...         capture_output=True,
...         text=True,
...         check=True
...     )
...     print(result.stdout.strip())
...     print("Git Status: Installed")
... 
... except (FileNotFoundError, subprocess.CalledProcessError):
...     print("Git Status: Not Installed")
... 
... print("\nIDE: Visual Studio Code")
... print("Runtime: Python")
... print("Environment verification completed!")
