import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as fh:
    data = fh.read()
# Parity lives in the last digit, so odd tokens (even 1,000-digit ones)
# never need converting; evens square exactly with Python big ints.
total = sum(
    (x := int(tok)) * x for tok in data.split() if tok[-1] in b"02468"
)
os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out", "w") as fh:
    fh.write(str(total) + "\n")
