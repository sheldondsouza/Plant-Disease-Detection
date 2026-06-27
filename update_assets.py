import glob
import os

files = glob.glob('templates/*.html')
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    content = content.replace('"assets/', '"/static/assets/')
    content = content.replace("'assets/", "'/static/assets/")
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)

print("Updated asset paths in HTML files.")
