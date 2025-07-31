import marimo

__generated_with = "0.10.6"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    return mo


@app.cell
def __(mo):
    mo.md(
        r"""
        # Module 1: Welcome to AI-Assisted Programming

        Welcome to the future of programming! You're about to learn Python using Claude Code, an AI assistant that transforms how we write software.

        ## What You'll Learn Today
        ✅ What Claude Code is and how it works  
        ✅ Install and configure Claude Code  
        ✅ Write your first AI-assisted Python code  
        ✅ Understand when to use AI vs traditional programming  

        ---
        """
    )
    return


@app.cell
def __(mo):
    mo.md(
        r"""
        ## Understanding AI-Assisted Programming

        Traditional programming requires you to know syntax, libraries, and patterns. AI-assisted programming lets you focus on **what** you want to accomplish while the AI helps with **how** to code it.

        ### The Old Way vs The New Way
        """
    )
    return


@app.cell
def __(mo):
    # Interactive comparison widget
    comparison_choice = mo.ui.radio(
        options=["Traditional Programming", "AI-Assisted Programming"],
        value="Traditional Programming",
        label="Choose an approach to see how it works:"
    )
    comparison_choice
    return comparison_choice


@app.cell
def __(comparison_choice, mo):
    if comparison_choice.value == "Traditional Programming":
        mo.md(
            """
            ### Traditional Programming Approach

            **Task**: Create a function to calculate compound interest

            **Process**:
            1. Research mathematical formula
            2. Learn Python function syntax
            3. Understand parameter passing
            4. Handle edge cases
            5. Write documentation
            6. Create test cases

            **Time**: 30-60 minutes for a beginner

            ```python
            def compound_interest(principal, rate, time, compound_freq=12):
                \"\"\"
                Calculate compound interest
                Args:
                    principal: Initial amount
                    rate: Annual interest rate (as decimal)
                    time: Time in years
                    compound_freq: Compounding frequency per year
                \"\"\"
                if principal <= 0 or rate < 0 or time < 0:
                    raise ValueError("Invalid input values")

                amount = principal * (1 + rate/compound_freq) ** (compound_freq * time)
                return round(amount, 2)
            ```
            """
        )
    else:
        mo.md(
            """
            ### AI-Assisted Programming Approach

            **Task**: Create a function to calculate compound interest

            **Process**:
            1. Ask Claude Code: "Create a Python function to calculate compound interest"
            2. Review and understand the generated code
            3. Test and refine if needed

            **Time**: 2-5 minutes

            **Your prompt**: `create a Python function to calculate compound interest with proper error handling and documentation`

            **Claude Code generates**:
            ```python
            def compound_interest(principal, rate, time, compound_freq=12):
                \"\"\"
                Calculate compound interest using the formula A = P(1 + r/n)^(nt)

                Args:
                    principal (float): Initial principal amount
                    rate (float): Annual interest rate (as decimal, e.g., 0.05 for 5%)
                    time (float): Time period in years
                    compound_freq (int): Number of times interest compounds per year

                Returns:
                    float: Final amount after compound interest
                \"\"\"
                if principal <= 0:
                    raise ValueError("Principal must be positive")
                if rate < 0:
                    raise ValueError("Interest rate cannot be negative")
                if time < 0:
                    raise ValueError("Time cannot be negative")
                if compound_freq <= 0:
                    raise ValueError("Compound frequency must be positive")

                amount = principal * (1 + rate / compound_freq) ** (compound_freq * time)
                return round(amount, 2)
            ```
            """
        )
    return


@app.cell
def __(mo):
    mo.md(
        r"""
        ## Interactive Learning Check

        Based on what you've seen, what's the main advantage of AI-assisted programming?
        """
    )
    return


@app.cell
def __(mo):
    quiz_1 = mo.ui.radio(
        options=[
            "AI writes perfect code without errors",
            "You don't need to understand programming concepts",
            "You can focus on problem-solving while AI handles syntax and implementation",
            "AI is always faster than human programmers"
        ],
        label="Select the best answer:"
    )
    quiz_1
    return quiz_1


@app.cell
def __(mo, quiz_1):
    if quiz_1.value:
        if "focus on problem-solving" in quiz_1.value:
            mo.md("✅ **Correct!** AI-assisted programming lets you focus on the 'what' while AI helps with the 'how'.")
        else:
            mo.md(
                "❌ **Not quite.** AI is a powerful tool, but you still need to understand concepts and verify the code works correctly.")
    return


@app.cell
def __(mo):
    mo.md(
        r"""
        ---
        ## Installing Claude Code

        Let's get Claude Code set up on your system. Follow along with this interactive installation guide.

        ### System Requirements Check
        """
    )
    return


@app.cell
def __(mo):
    import platform
    import subprocess
    import sys

    # System information display
    system_info = f"""
    **Your System Information:**
    - Operating System: {platform.system()} {platform.release()}
    - Python Version: {sys.version.split()[0]}
    - Architecture: {platform.machine()}
    """

    mo.md(system_info)
    return platform, subprocess, sys, system_info


@app.cell
def __(mo):
    # Interactive installation checklist
    installation_steps = mo.ui.form({
        "nodejs_installed": mo.ui.checkbox(label="Node.js 18+ installed"),
        "npm_configured": mo.ui.checkbox(label="npm properly configured (no sudo required)"),
        "git_installed": mo.ui.checkbox(label="Git version control installed"),
        "internet_connection": mo.ui.checkbox(label="Active internet connection"),
        "anthropic_account": mo.ui.checkbox(label="Anthropic account created")
    })

    mo.md("**Installation Prerequisites Checklist:**")
    return installation_steps


@app.cell
def __(installation_steps, mo):
    mo.vstack([installation_steps])
    return


@app.cell
def __(installation_steps, mo):
    if installation_steps.value:
        completed_steps = sum(installation_steps.value.values())
        total_steps = len(installation_steps.value)

        progress_bar = f"Progress: {completed_steps}/{total_steps} ({'●' * completed_steps}{'○' * (total_steps - completed_steps)})"

        if completed_steps == total_steps:
            status = "🎉 **Ready to install Claude Code!**"
            next_steps = """
            ### Installation Commands

            Run these commands in your terminal:

            ```bash
            # Configure npm (prevents permission issues)
            mkdir -p ~/.npm-global
            npm config set prefix ~/.npm-global
            echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.bashrc
            source ~/.bashrc

            # Install Claude Code
            npm install -g @anthropic-ai/claude-code

            # Verify installation
            claude --version
            claude doctor
            ```
            """
        elif completed_steps >= 3:
            status = "⚠️ **Almost ready** - complete the remaining steps"
            next_steps = ""
        else:
            status = "❌ **Not ready yet** - please complete the prerequisites"
            next_steps = ""

        mo.md(f"{progress_bar}\n\n{status}\n\n{next_steps}")
    else:
        completed_steps = next_steps = progress_bar = status = total_steps = None
        mo.md("*Complete the checklist above to see your progress*")
    return completed_steps, next_steps, progress_bar, status, total_steps


@app.cell
def __(mo):
    mo.md(
        r"""
        ## Claude Code Command Simulator

        Practice using Claude Code commands in this safe simulator before using the real tool.
        """
    )
    return


@app.cell
def __(mo):
    # Interactive terminal simulator
    terminal_input = mo.ui.text_area(
        placeholder="Try typing: claude --help",
        label="Terminal Command:",
        full_width=True
    )

    execute_button = mo.ui.button(label="Execute Command", kind="success")

    mo.hstack([terminal_input, execute_button])
    return execute_button, terminal_input


@app.cell
def __(execute_button, mo, terminal_input):
    if execute_button.value and terminal_input.value:
        command = terminal_input.value.strip().lower()

        # Simulate different Claude Code commands
        if command == "claude --help":
            output = """
            Claude Code - AI-powered coding assistant

            Usage: claude [options] [prompt]

            Options:
              --version, -v     Show version number
              --print, -p       Print mode - execute and exit
              --continue, -c    Continue previous conversation
              --resume, -r      Resume specific conversation
              --help, -h        Show this help message

            Interactive Commands (inside claude session):
              /clear            Clear conversation history
              /exit             End current session
              /help             Show available commands
              /status           Show account and usage info
            """
        elif command == "claude --version":
            output = "Claude Code version 2.1.4"
        elif command == "claude doctor":
            output = """
            🔍 Claude Code Health Check

            ✅ Node.js: v20.11.0 (OK)
            ✅ npm: v10.2.4 (OK)
            ✅ Internet connection: Active
            ✅ Authentication: Valid token
            ✅ Claude API: Accessible

            All systems operational! 🚀
            """
        elif command == "claude":
            output = """
            Welcome to Claude Code! 🤖

            Type your request in natural language and I'll help you code.
            Use /help for available commands, /exit to quit.

            claude> _
            """
        else:
            output = f"Command not recognized: {terminal_input.value}\nTry: claude --help"

        mo.md(f"""
        **Terminal Output:**
        ```
        $ {terminal_input.value}
        {output}
        ```
        """)
    else:
        command = output = None
        mo.md("*Enter a command above and click Execute to see the output*")
    return command, output


@app.cell
def __(mo):
    mo.md(
        r"""
        ## Your First AI-Assisted Python Code

        Let's write your first Python program with AI assistance! We'll create a simple greeting program.
        """
    )
    return


@app.cell
def __(mo):
    # Interactive code generation
    user_name = mo.ui.text(
        placeholder="Enter your name",
        label="What's your name?",
        kind="text"
    )

    favorite_language = mo.ui.dropdown(
        options=["Python", "JavaScript", "Java", "C++", "Go", "Rust"],
        value="Python",
        label="What's your favorite programming language?"
    )

    mo.vstack([user_name, favorite_language])
    return favorite_language, user_name


@app.cell
def __(favorite_language, mo, user_name):
    if user_name.value and favorite_language.value:
        # This simulates what Claude Code would generate
        generated_code = f'''
def create_personalized_greeting(name, language):
    """
    Create a personalized greeting for a programmer

    Args:
        name (str): The person's name
        language (str): Their favorite programming language

    Returns:
        str: A personalized greeting message
    """
    greetings = {{
        "Python": "Welcome to the world of clean, readable code!",
        "JavaScript": "Ready to build amazing web experiences!",
        "Java": "Object-oriented programming excellence awaits!",
        "C++": "Low-level control and high performance ahead!",
        "Go": "Concurrent programming made simple!",
        "Rust": "Memory safety without garbage collection!"
    }}

    greeting = greetings.get(language, "Happy coding!")
    return f"Hello, {{name}}! {{greeting}} Let's code together! 🚀"

# Generate your personalized greeting
my_greeting = create_personalized_greeting("{user_name.value}", "{favorite_language.value}")
print(my_greeting)
'''

        mo.md(f"""
        **AI-Generated Code** (simulated Claude Code output):

        ```python
        {generated_code}
        ```

        **Output:**
        ```
        Hello, {user_name.value}! Welcome to the world of clean, readable code! Let's code together! 🚀
        ```
        """)
    else:
        generated_code = None
        mo.md("*Enter your name and select a language above to see the generated code*")
    return generated_code


@app.cell
def __(mo):
    mo.md(
        r"""
        ## Understanding the Generated Code

        Let's break down what the AI created for us:
        """
    )
    return


@app.cell
def __(mo):
    code_explanation = mo.ui.tabs({
        "Function Definition": mo.md("""
        ```python
        def create_personalized_greeting(name, language):
        ```

        **What it does**: Defines a function that takes two parameters
        - `name`: The person's name (string)
        - `language`: Their favorite programming language (string)

        **Why it's good**: Functions make code reusable and organized
        """),

        "Documentation": mo.md("""
        ```python
        \"\"\"
        Create a personalized greeting for a programmer

        Args:
            name (str): The person's name
            language (str): Their favorite programming language

        Returns:
            str: A personalized greeting message
        \"\"\"
        ```

        **What it does**: Documents what the function does, its parameters, and return value

        **Why it's good**: Good documentation helps others (and your future self) understand the code
        """),

        "Data Structure": mo.md("""
        ```python
        greetings = {
            "Python": "Welcome to the world of clean, readable code!",
            "JavaScript": "Ready to build amazing web experiences!",
            # ... more languages
        }
        ```

        **What it does**: Creates a dictionary mapping languages to specific messages

        **Why it's good**: Using data structures makes the code flexible and easy to extend
        """),

        "String Formatting": mo.md("""
        ```python
        return f"Hello, {name}! {greeting} Let's code together! 🚀"
        ```

        **What it does**: Uses f-string formatting to create a personalized message

        **Why it's good**: F-strings are the modern, readable way to format strings in Python
        """)
    })

    code_explanation
    return code_explanation


@app.cell
def __(mo):
    mo.md(
        r"""
        ## When to Use AI vs Traditional Programming

        Understanding when to leverage AI assistance is crucial for becoming an effective programmer.
        """
    )
    return


@app.cell
def __(mo):
    scenarios = [
        {
            "scenario": "Learning a new Python concept",
            "ai_approach": "Ask AI to explain with examples",
            "traditional": "Read documentation and tutorials",
            "best": "ai",
            "reason": "AI provides personalized explanations and interactive examples"
        },
        {
            "scenario": "Writing boilerplate code",
            "ai_approach": "Generate template with AI",
            "traditional": "Copy from previous projects",
            "best": "ai",
            "reason": "AI generates fresh, clean boilerplate tailored to your needs"
        },
        {
            "scenario": "Understanding error messages",
            "ai_approach": "Ask AI to explain the error",
            "traditional": "Google the error message",
            "best": "both",
            "reason": "AI for quick explanation, traditional for community solutions"
        },
        {
            "scenario": "Learning debugging skills",
            "ai_approach": "Ask AI to fix the bug",
            "traditional": "Step through code manually",
            "best": "traditional",
            "reason": "Manual debugging builds essential problem-solving skills"
        },
        {
            "scenario": "Creating complex algorithms",
            "ai_approach": "Describe the problem to AI",
            "traditional": "Research and implement yourself",
            "best": "both",
            "reason": "AI for initial approach, manual refinement for optimization"
        }
    ]

    scenario_selector = mo.ui.dropdown(
        options=[s["scenario"] for s in scenarios],
        label="Select a programming scenario:"
    )

    scenario_selector
    return scenario_selector, scenarios


@app.cell
def __(mo, scenario_selector, scenarios):
    if scenario_selector.value:
        selected = next(s for s in scenarios if s["scenario"] == scenario_selector.value)

        if selected["best"] == "ai":
            recommendation = "🤖 **Use AI Assistance**"
            color = "green"
        elif selected["best"] == "traditional":
            recommendation = "👨‍💻 **Use Traditional Methods**"
            color = "orange"
        else:
            recommendation = "🔄 **Use Both Approaches**"
            color = "blue"

        mo.md(f"""
        ### {selected["scenario"]}

        **AI Approach**: {selected["ai_approach"]}  
        **Traditional Approach**: {selected["traditional"]}

        {recommendation}

        **Why**: {selected["reason"]}
        """)
    else:
        color = recommendation = selected = None
        mo.md("*Select a scenario above to see the recommendation*")
    return color, recommendation, selected


@app.cell
def __(mo):
    mo.md(
        r"""
        ## Practice: Your First AI-Assisted Project

        Let's practice what you've learned by creating a simple Python program with AI assistance.
        """
    )
    return


@app.cell
def __(mo):
    project_prompt = mo.ui.text_area(
        placeholder="Describe what you want to create (e.g., 'a program that converts temperatures between Celsius and Fahrenheit')",
        label="What would you like to build?",
        full_width=True,
        rows=3
    )

    generate_code_btn = mo.ui.button(label="Generate Code with AI", kind="success")

    mo.vstack([project_prompt, generate_code_btn])
    return generate_code_btn, project_prompt


@app.cell
def __(generate_code_btn, mo, project_prompt):
    if generate_code_btn.value and project_prompt.value:
        # This simulates Claude Code generating appropriate code based on the prompt
        prompt = project_prompt.value.lower()

        if "temperature" in prompt and "convert" in prompt:
            simulated_code = '''
def celsius_to_fahrenheit(celsius):
    """
    Convert temperature from Celsius to Fahrenheit

    Args:
        celsius (float): Temperature in Celsius

    Returns:
        float: Temperature in Fahrenheit
    """
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """
    Convert temperature from Fahrenheit to Celsius

    Args:
        fahrenheit (float): Temperature in Fahrenheit

    Returns:
        float: Temperature in Celsius
    """
    return (fahrenheit - 32) * 5/9

def temperature_converter():
    """
    Interactive temperature converter program
    """
    print("Temperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Choose conversion (1 or 2): ")

    if choice == "1":
        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = celsius_to_fahrenheit(celsius)
        print(f"{celsius}°C = {fahrenheit:.2f}°F")
    elif choice == "2":
        fahrenheit = float(input("Enter temperature in Fahrenheit: "))
        celsius = fahrenheit_to_celsius(fahrenheit)
        print(f"{fahrenheit}°F = {celsius:.2f}°C")
    else:
        print("Invalid choice!")

# Run the converter
if __name__ == "__main__":
    temperature_converter()
'''
        elif "calculator" in prompt:
            simulated_code = '''
def add(x, y):
    """Add two numbers"""
    return x + y

def subtract(x, y):
    """Subtract two numbers"""
    return x - y

def multiply(x, y):
    """Multiply two numbers"""
    return x * y

def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

def calculator():
    """
    Simple calculator program
    """
    print("Simple Calculator")
    print("Available operations: +, -, *, /")

    while True:
        try:
            num1 = float(input("Enter first number (or 'quit' to exit): "))
            operation = input("Enter operation (+, -, *, /): ")
            num2 = float(input("Enter second number: "))

            if operation == '+':
                result = add(num1, num2)
            elif operation == '-':
                result = subtract(num1, num2)
            elif operation == '*':
                result = multiply(num1, num2)
            elif operation == '/':
                result = divide(num1, num2)
            else:
                print("Invalid operation!")
                continue

            print(f"Result: {num1} {operation} {num2} = {result}")

        except ValueError:
            print("Please enter valid numbers!")
        except KeyboardInterrupt:
            print("\\nGoodbye!")
            break

# Run the calculator
if __name__ == "__main__":
    calculator()
'''
        else:
            # Generic program template
            simulated_code = f'''
def main():
    """
    Main program function based on your request:
    "{project_prompt.value}"
    """
    print("This is a template for your program idea!")
    print("Here's what we could build together:")
    print("- User input handling")
    print("- Data processing")
    print("- Results display")

    # TODO: Implement your specific requirements
    user_input = input("Enter some data: ")
    print(f"You entered: {{user_input}}")

    # Add your program logic here
    result = process_data(user_input)
    print(f"Result: {{result}}")

def process_data(data):
    """
    Process the input data according to your requirements

    Args:
        data: Input data to process

    Returns:
        Processed result
    """
    # This is where your specific logic would go
    return f"Processed: {{data}}"

if __name__ == "__main__":
    main()
'''

        mo.md(f"""
        **AI-Generated Code** (simulated Claude Code output):

        ```python
        {simulated_code}
        ```

        ### Code Analysis
        Notice how the AI:
        - ✅ Created well-documented functions
        - ✅ Added error handling where appropriate
        - ✅ Included a main program structure
        - ✅ Used descriptive variable names
        - ✅ Followed Python best practices

        **Next Steps**: In a real Claude Code session, you could ask:
        - "Add input validation for negative numbers"
        - "Create unit tests for these functions"
        - "Add a GUI interface using tkinter"
        """)
    else:
        prompt = simulated_code = None
        mo.md("*Enter a project description above and click Generate Code to see the AI output*")
    return prompt, simulated_code


@app.cell
def __(mo):
    mo.md(
        r"""
        ## Module Summary and Self-Assessment

        Congratulations! You've completed Module 1. Let's review what you've learned.
        """
    )
    return


@app.cell
def __(mo):
    # Self-assessment checklist
    learning_checklist = mo.ui.form({
        "understand_ai_programming": mo.ui.checkbox(label="I understand what AI-assisted programming is"),
        "know_installation": mo.ui.checkbox(label="I know how to install Claude Code"),
        "basic_commands": mo.ui.checkbox(label="I can use basic Claude Code commands"),
        "when_to_use_ai": mo.ui.checkbox(label="I understand when to use AI vs traditional methods"),
        "can_read_code": mo.ui.checkbox(label="I can read and understand AI-generated Python code"),
        "ready_for_module2": mo.ui.checkbox(label="I'm ready to move on to Python fundamentals")
    })

    mo.md("**Self-Assessment - Check off what you've mastered:**")
    return learning_checklist


@app.cell
def __(learning_checklist, mo):
    mo.vstack([learning_checklist])
    return


@app.cell
def __(learning_checklist, mo):
    if learning_checklist.value:
        completed = sum(learning_checklist.value.values())
        total = len(learning_checklist.value)

        mastery_percentage = (completed / total) * 100

        if mastery_percentage >= 80:
            status = "🎉 **Excellent!** You're ready for Module 2"
            color = "green"
        elif mastery_percentage >= 60:
            status = "👍 **Good progress!** Review any unchecked areas before continuing"
            color = "orange"
        else:
            status = "📚 **Keep learning!** Revisit the concepts you haven't mastered"
            color = "red"

        mo.md(f"""
        **Mastery Level**: {mastery_percentage:.0f}% ({completed}/{total})

        {status}

        ### What's Next?
        In **Module 2: Python Fundamentals with AI Assistance**, you'll learn:
        - Variables and data types
        - Basic operations and expressions  
        - Effective prompting strategies
        - Debugging with AI help
        - Building your first real Python programs
        """)
    else:
        color = completed = mastery_percentage = status = total = None
        mo.md("*Complete the self-assessment above to see your progress*")
    return color, completed, mastery_percentage, status, total


@app.cell
def __(mo):
    mo.md(
        r"""
        ## Additional Resources

        ### Official Documentation
        - [Claude Code Documentation](https://docs.anthropic.com/claude-code) - Official guide and reference
        - [Python.org](https://python.org) - Official Python documentation

        ### Practice Opportunities
        - Set up Claude Code on your local machine
        - Try the temperature converter example
        - Experiment with different prompting styles

        ### Community Support
        - Claude Code Discord community
        - Stack Overflow for Python questions
        - GitHub for code examples and projects

        ---

        **Ready to continue?** Proceed to **Module 2: Python Fundamentals with AI Assistance**
        """
    )
    return


if __name__ == "__main__":
    app.run()