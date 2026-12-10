import os
import subprocess
import sys
from google import genai


def explain_error(command, error_output):
  api_key = os.environ.get("GEMINI_API_KEY")
  if not api_key:
    print(
        "\n[Error] GEMINI_API_KEY set pannala! Terminal-la 'set"
        " GEMINI_API_KEY=your_key' run pannunga."
    )
    return

  client = genai.Client(api_key=api_key)

  prompt = f"""
    You are an expert developer assistant. A user ran the following command in their terminal and got an error.
    
    Command: {command}
    Error Output:
    {error_output}
    
    Provide a clear, concise explanation of why this error happened and the exact steps or code fix to resolve it. Keep it brief and easy to read in a terminal.
    """

  print("\nAsking Gemini for a fix...\n")
  try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    print("--- Gemini Explanation & Fix ---")
    print(response.text)
  except Exception as e:
    print(f"API Error: {e}")


def main():
  if len(sys.argv) < 2:
    print("Usage: python -m explain_my_error.cli <command_to_run>")
    sys.exit(1)

  command = sys.argv[1:]
  command_str = " ".join(command)
  print(f"Running: {command_str}...")

  result = subprocess.run(command, capture_output=True, text=True)

  if result.returncode == 0:
    print(result.stdout)
  else:
    print("\n--- Error Detected! ---")
    error_msg = result.stderr or result.stdout
    print(error_msg)
    explain_error(command_str, error_msg)


if __name__ == "__main__":
  main()