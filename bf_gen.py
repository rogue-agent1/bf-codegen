#!/usr/bin/env python3
"""Generate Brainfuck code that outputs given text."""
import sys

def generate(text):
    code = []
    current = 0
    for ch in text:
        target = ord(ch)
        diff = target - current
        if diff > 0: code.append('+' * diff)
        else: code.append('-' * (-diff))
        code.append('.')
        current = target
    return ''.join(code)

def generate_optimized(text):
    code = []; current = 0
    for ch in text:
        target = ord(ch); diff = target - current
        if abs(diff) > 15:
            # Use loop
            n = round(target ** 0.5)
            m = target // n; r = target - n * m
            code.append('>' + '+' * n + '[<' + '+' * m + '>-]<')
            if r > 0: code.append('+' * r)
            elif r < 0: code.append('-' * (-r))
        else:
            if diff > 0: code.append('+' * diff)
            elif diff < 0: code.append('-' * (-diff))
        code.append('.')
        current = target
    return ''.join(code)

if __name__ == '__main__':
    if len(sys.argv) < 2: print("Usage: bf_gen.py <text> [--optimized]"); sys.exit(1)
    text = ' '.join(sys.argv[1:]).replace('--optimized','').strip()
    opt = '--optimized' in sys.argv
    code = generate_optimized(text) if opt else generate(text)
    print(code)
    print(f"\n# Length: {len(code)} chars for '{text}'")
