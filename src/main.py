import argparse
import sys
from lark import Lark


grammar = r"""
    start: value

    value: number
         | array

    number: SIGNED_NUMBER

    array: "[" [value ("," value)*] "]"

    %import common.SIGNED_NUMBER
    %import common.WS
    %ignore WS
"""


def main():
    parser = argparse.ArgumentParser(
        description="Учебный конфигурационный язык — вариант 11"
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Путь к выходному XML-файлу"
    )

    args = parser.parse_args()

    text = sys.stdin.read()

    parser_lark = Lark(grammar, start="start")
    tree = parser_lark.parse(text)

    print(tree.pretty())


if __name__ == "__main__":
    main()
