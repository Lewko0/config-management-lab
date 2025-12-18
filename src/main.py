import argparse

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

    print("Программа запущена")
    print(f"Выходной файл: {args.output}")

if __name__ == "__main__":
    main()
