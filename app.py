from core.engine import NoahEngine


def main():
    print("=" * 50)
    print("              NOAH")
    print("=" * 50)

    print("\nType 'exit' anytime.\n")

    engine = NoahEngine()

    while True:
        message = input("You: ")

        if message.lower() == "exit":
            print("\nNoah: Goodbye.")
            break

        reply = engine.chat(message)

        print()
        print("Noah:")
        print(reply)
        print()


if __name__ == "__main__":
    main()
