import os
import sys

# Add the current directory to sys.path to ensure imports work correctly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent import root_agent

def main():
    print("Welcome to BlogMyNotes (Relearn.ing Editor)")
    print("-------------------------------------------")
    print("Enter the path to your notes image or type your raw notes below.")
    print("Type 'exit' to quit.")

    while True:
        user_input = input("\n> ")
        if user_input.lower() in ['exit', 'quit']:
            break
        
        if not user_input.strip():
            continue

        try:
            print("\nProcessing... (This triggers the Research -> Critique -> Refine loop)")
            # Assuming root_agent has a standard invoke or query method from google-adk
            # If the library uses a different invocation, we adapt.
            # Based on standard agent patterns:
            response = root_agent.invoke(user_input) 
            print("\nResult:")
            print(response)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()

