import main

def print_welcome():
    print("Welcome to the Wikipedia Speedrunner Bot!")
    print("=" * 40)
    print("This bot navigates from a starting Wikipedia page to a target page using only links found on the current page.")
    print("Rules:")
    print("1. Start and End must be valid Wikipedia URLs.")
    print("2. The bot cannot backtrack.")
    print("3. Only links on the current page are valid.")
    print("=" * 40)

def get_input():
    start_url = input("Enter Start URL: ").strip()
    end_url = input("Enter End URL: ").strip()
    visualize_input = input("Visualize with Selenium? (y/n): ").strip().lower()
    visualize = visualize_input == 'y'
    
    print("\nChoose embedding model:")
    print("1. Dynamic (Ollama) - Slower, context-aware")
    print("2. Static (Model2Vec) - Faster, static embeddings")
    model_choice = input("Enter choice (1/2): ").strip()
    
    model_type = "static" if model_choice == "2" else "dynamic"
    
    return start_url, end_url, visualize, model_type

if __name__ == "__main__":
    print_welcome()
    start, end, viz, model_type = get_input()
    if start and end:
        main.main(start, end, viz, model_type)
    else:
        print("Invalid input. Please provide both URLs.")
