import os
parts = []
parts.append("LateAgain turns one tap into a boss-ready excuse ")
parts.append("before your coffee cools. ")
parts.append("Pick traffic, alarm, cat or calendar chaos; ")
parts.append("get a believable line with a time, a place ")
parts.append("and just enough shame, plus a follow-up ")
parts.append("if your manager replies 'really?' ")
parts.append("Save favourites, schedule tomorrow's alibi, ")
parts.append("and arrive late sounding oddly prepared. ")
parts.append("Download LateAgain and make 9:07 look planned.")

entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
