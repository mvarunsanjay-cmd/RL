from groq import generate_response

def reinforcement_learning_response():
    print("Reinforcement learning Activity")
    prompt = input("Enter a prompt for the AI model (e.g., 'Describe the lion'):").strip()
    if not prompt:
        print("Please enter a prompt to run the activity.")
        return
    initial_response = generate_response(prompt, temperature = 0.3, max_tokens= 1024)
    print("Initial AI Response: {initial_response}")
    try:
        ratings = int(input("Rate the response from 1 (bad) to 5 (good): ").strip())
        if ratings < 1 or ratings >5:
            print("Invalid rating. Using 3.")
    except ValueError:
        print("invalid response. defaulting to 3")
        ratings = 3
    feedback = input("Provide feedback for improvement: ")
    improved_response = f"{initial_response} (Improved with your feedback: {feedback})"

    print(f"\nImproved AI Response: {improved_response}")

    print("\nReflection:")
    print("1. How did the model's response improve with feedback?")
    print("2. How does reinforcement learning help AI to improve its performance over time?")
def role_based_response_activity():
    print("\n=== ROLE-BASED PROMPTS ACTIVITY ===\n")
    category = input("Enter a category (e.g., science, history, math):")
    


    
        
    

