import argparse
import sys
from lark import Lark
from lark import Transformer
import xml.etree.ElementTree as ET



grammar = r"""
    start: statement+

    statement: def_stmt
             | value

    def_stmt: "(" "def" NAME value ")"

    value: number
         | array
         | var_ref

    var_ref: "$(" NAME ")"

    number: SIGNED_NUMBER

    array: "[" [value ("," value)*] "]"

    NAME: /[_a-z]+/

    %import common.SIGNED_NUMBER
    %import common.WS
    %ignore WS
"""


from lark import Transformer


class EvalTransformer(Transformer):
    def __init__(self):
        super().__init__()
        self.constants = {}

    def start(self, items):
        return items[-1]

    def statement(self, items):
        return items[0]

    def value(self, items):
        return items[0]

    def def_stmt(self, items):
        name = items[0]
        value = items[1]
        self.constants[name] = value
        return None

    def var_ref(self, items):
        name = items[0]
        if name not in self.constants:
            raise ValueError(f"Undefined constant: {name}")
        return self.constants[name]

    def array(self, items):
        return items

    def number(self, items):
        return float(items[0])

    def NAME(self, token):
        return str(token)



def value_to_xml(value):
    if isinstance(value, list):
        elem = ET.Element("array")
        for item in value:
            elem.append(value_to_xml(item))
        return elem
    else:
        elem = ET.Element("number")
        elem.text = str(value)
        return elem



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
    result = EvalTransformer().transform(tree)
    xml_root = value_to_xml(result)
    tree_xml = ET.ElementTree(xml_root)
    tree_xml.write(args.output, encoding="utf-8", xml_declaration=True)

    print(f"XML saved to {args.output}")


if __name__ == "__main__":
    main()
