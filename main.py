from os import environ, listdir, open as os_open, write, _exit

indir = environ.get("MAKEFUN_INPUT_DIR", "/input")
name = listdir(indir)[0]
data = open(indir + "/" + name, "rb", buffering=0).read()

# Bulk-collapse long runs of one identical newline record before tokenizing.
# Candidates come from the head sample; only exact whole records collapse and
# one occurrence is preserved, so the later set count stays exact.
head = data[:4096].split()
collapsed = False
if len(head) > 2:
    for cand in (head[1], head[2], head[len(head) // 2]):
        rec = cand + b"\n"
        block = b"\n" + rec * 32
        if block in data[:65536]:
            data = data.replace(block, b"\n" + rec)
            collapsed = True
            break

unique = None
if not collapsed and len(data) > 100000:
    # Runs path: newline-only layout with many adjacent duplicates in sample.
    sample = data[:8192].split()
    adjacent = sum(1 for a, b in zip(sample, sample[1:]) if a == b)
    if adjacent > len(sample) // 4 and b" " not in data and b"\t" not in data:
        from re import findall

        body = data[data.find(b"\n") + 1:]
        unique = set(findall(rb"(.+)\n(?:\1\n)*", body))

if unique is None:
    tokens = data.split()
    tokens[0] = tokens[1]
    unique = set(tokens)

outdir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
fd = os_open(outdir + "/" + name[:-3] + ".out", 0o1101, 0o644)
write(fd, str(len(unique)).encode())
_exit(0)
