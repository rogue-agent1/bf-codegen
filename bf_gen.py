#!/usr/bin/env python3
"""bf_gen - Generate Brainfuck code that outputs given text."""
import sys

def generate(text):
    code = []
    current = 0
    for c in text:
        target = ord(c)
        diff = target - current
        if diff > 0: code.append('+' * diff)
        elif diff < 0: code.append('-' * (-diff))
        code.append('.')
        current = target
    return ''.join(code)

def generate_optimized(text):
    code = []
    # Use cell 0 as multiplier, cell 1 as output
    current = 0
    for c in text:
        target = ord(c)
        if abs(target - current) > 20:
            # Use multiplication
            best = None
            for a in range(1, 20):
                b = target // a
                remainder = target - a * b
                cost = a + b + abs(remainder) + 6
                if best is None or cost < best[0]:
                    best = (cost, a, b, remainder)
            _, a, b, rem = best
            code.append('>' + '+' * a + '[<' + '+' * b + '>-]<')
            if rem > 0: code.append('+' * rem)
            elif rem < 0: code.append('-' * (-rem))
            code.append('.')
            current = target
        else:
            diff = target - current
            if diff > 0: code.append('+' * diff)
            elif diff < 0: code.append('-' * (-diff))
            code.append('.')
            current = target
    return ''.join(code)

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: bf_gen.py TEXT [--optimized]"); return
    text = ' '.join(a for a in args if not a.startswith('--'))
    if '--optimized' in args:
        print(generate_optimized(text))
    else:
        print(generate(text))
    print(f"\n# Output: {text}")

if __name__ == '__main__': main()
