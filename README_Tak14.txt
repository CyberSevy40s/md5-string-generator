Task  Random String with MD5 Prefix
=======================================

Description
-----------
This Python script generates a random string of a defined length such that its
MD5 hash begins with a specific first byte (two hex characters).
The script prints the result and also saves the random string to a file.

It was created to fulfill the requirements of the technical exercise.

Requirements
------------
- Python 3.7+ must be installed.

Check Python version:
    python --version
or
    python3 --version

How to Run
----------
The script can be executed in two ways:

1) From Visual Studio / Visual Studio Code:
   - Open Visual Studio or VS Code.
   - Open the folder where `task14.py` is located.
   - Use the integrated terminal (menu: View → Terminal).
   - Run one of the commands below (examples).

2) From the system terminal:
   - Windows: open PowerShell, navigate to the folder with `task14.py`:
       cd C:\Users\<YourName>\Desktop\Task14
       python task14.py
   - macOS/Linux: open Terminal, navigate to the folder:
       cd ~/Desktop/Task14
       python3 task14.py

Usage
-----
    python task14.py [-n LENGTH] [-m MD5_FIRST_BYTE] [-f FILE]

Parameters:
- -n, --length          Length of the random string (default: 10)
- -m, --md5-first-byte  First byte of MD5 in hex, e.g. 0a, bb, fa (default: 0x00)
- -f, --file            Output filename (default: randomfile.txt)

Examples
--------
1. Default:
    python task14.py
Output:
    [+] Got in 24 : 00544b0ee6883e1da47b67808efa5483 RNAP87J52P
Result saved in randomfile.txt

2. MD5 must start with 0a:
    python task14.py -m 0a

3. MD5 must start with bb, string length 23:
    python task14.py -m bb -n 23

4. MD5 must start with fa, string length 40, output to out.txt:
    python task14.py -m fa -n 40 -f out.txt

Output Files
------------
- By default, the result is stored in randomfile.txt
- If another file is specified with -f, the string will be saved there instead.

To check the content:
    type randomfile.txt   (Windows)
    cat randomfile.txt    (macOS/Linux)

Notes
-----
- The script uses brute force. On average, ~256 attempts are needed to match
  the required first byte.
- Results will vary on every execution because strings are random.

Conclusion
----------
The script successfully generates random strings with:
- Defined length
- MD5 hash starting with a defined first byte
- File output support

It fulfills the requirements of Task.
