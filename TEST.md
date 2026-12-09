# How this entry was checked

## Compile

```bash
python3 -m py_compile main.py
```

Finishes silently, with no errors.

## Run twice, compare bytes

```bash
rm -rf /tmp/out-eth-1 /tmp/out-eth-2
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-eth-1 python3 main.py
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-eth-2 python3 main.py
cmp /tmp/out-eth-1/entry.txt /tmp/out-eth-2/entry.txt
```

`cmp` stays quiet: the two outputs are byte-identical. `main.py`
writes a fixed string only — no clock, no random numbers, no
downloads — so the same source always yields the same text. After
writing, `main.py` reads the file back and compares it with the
entry, failing loudly if the bytes on disk differ.

## Gate

```bash
python3 -c "t=open('/tmp/out-eth-1/entry.txt',encoding='utf-8').read(); print(len(t), t.count('.'))"
wc -c /tmp/out-eth-1/entry.txt
```

The entry is two sentences, 194 characters (194 bytes), inside the
required 1–240 character range, with no trailing newline. It states
one direction (falls), one checkable catalyst (the Fed's December 9
rate decision), and one exact invalidation price ($1,500).
