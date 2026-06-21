#!/usr/bin/env python3
"""Simple CLI calculator.

Usage examples:
  python calculator.py 2 + 3
  python calculator.py -e "2 + 3"
  python calculator.py    # enters interactive REPL
"""
import argparse
import operator
import sys

OPS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
    '%': operator.mod,
    '**': operator.pow,
}

def eval_expr(a, op, b):
    try:
        a = float(a)
        b = float(b)
        if op == '/' and b == 0:
            return "Error: division by zero"
        return OPS[op](a, b)
    except KeyError:
        return f"Unsupported operator: {op}"
    except Exception as e:
        return f"Error: {e}"


def main():
    parser = argparse.ArgumentParser(prog='cli-calc', description='Simple CLI calculator')
    parser.add_argument('a', nargs='?', help='left operand or expression like "2 + 2"')
    parser.add_argument('op', nargs='?', help='operator (+ - * / % **)')
    parser.add_argument('b', nargs='?', help='right operand')
    parser.add_argument('--expr', '-e', help='expression quoted, e.g. "2 + 3"')
    args = parser.parse_args()

    if args.expr:
        parts = args.expr.split()
        if len(parts) == 3:
            res = eval_expr(parts[0], parts[1], parts[2])
        else:
            print("Expression must be like: 2 + 3")
            sys.exit(1)
    elif args.a and args.op and args.b:
        res = eval_expr(args.a, args.op, args.b)
    else:
        # interactive REPL
        try:
            while True:
                line = input("calc> ").strip()
                if not line:
                    continue
                if line in ('exit', 'quit', 'q'):
                    break
                parts = line.split()
                if len(parts) != 3:
                    print("Enter: <num> <op> <num>")
                    continue
                print(eval_expr(parts[0], parts[1], parts[2]))
            return
        except (EOFError, KeyboardInterrupt):
            print()
            return
    print(res)


if __name__ == '__main__':
    main()
