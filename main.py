from llm_file_assistant import run_assistant


def main():
    print("===== LLM File Assistant (Gemini) =====")
    print("Type 'exit' to quit.\n")

    while True:
        user_query = input("Ask: ")

        if user_query.lower() == "exit":
            print("Goodbye 👋")
            break

        result = run_assistant(user_query)

        print("\nResponse:")
        print(result)
        print("-" * 50)


if __name__ == "__main__":
    main()
