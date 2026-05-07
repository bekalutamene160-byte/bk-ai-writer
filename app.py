from core.pipeline import run_pipeline

if __name__ == "__main__":
    topic = input("Enter topic: ")
    result = run_pipeline(topic)

    print("\n🔥 FINAL OUTPUT\n")
    print(result)