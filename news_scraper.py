from urllib.request import urlopen
import re

url = "https://www.bbc.com/news"
html = urlopen(url).read().decode("utf-8")

html = re.sub(r"(?is)<(script|style|noscript).?>.?</\1>", "", html)
html = re.sub(r"<!--(.*?)-->", "", html, flags=re.DOTALL)
html = re.sub(r"<.*?>", "", html)

lines = [line.strip() for line in html.splitlines() if line.strip()]

with open("clean_text.txt", "w", encoding="utf-8") as f:
    for line in lines:
        f.write(line + "\n")

print("\n✅ Clean readable text saved to clean_text.txt\n")
print("\n".join(lines))
