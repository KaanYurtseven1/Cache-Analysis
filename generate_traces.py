import random

# DineroIV traditional din format:
# 0 = read
# 1 = write

with open("matrix.trace", "w") as f:
    baseA = 0x1000
    baseB = 0x2000
    baseC = 0x3000

    for i in range(1000):
        f.write(f"0 {baseA + (i % 256) * 4:04X}\n")
        f.write(f"0 {baseB + (i % 256) * 4:04X}\n")
        f.write(f"1 {baseC + (i % 256) * 4:04X}\n")

with open("stride.trace", "w") as f:
    addr = 0
    for i in range(1000):
        f.write(f"0 {addr:04X}\n")
        addr += 64

with open("linkedlist.trace", "w") as f:
    for i in range(1000):
        addr = random.randint(0, 65535)
        addr = addr - (addr % 4)
        f.write(f"0 {addr:04X}\n")
