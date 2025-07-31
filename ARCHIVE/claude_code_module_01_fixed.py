import marimo

__generated_with = "0.10.6"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import platform
    import subprocess
    import sys
    return mo, platform, subprocess, sys


@app.cell
def __(mo):
    # Title and Introduction
    mo.md(
        """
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
    # Understanding AI-Assisted Programming
    mo.md(
        """
        ## Understanding AI-Assisted Programming

        Traditional programming requires you to know syntax, libraries, and patterns. AI-assisted programming lets you focus on **what** you want to accomplish while the AI helps with **how** to code it.

        ### The Old Way vs The New Way
        """
    )
    return


@app.cell
def __(mo):
    # Interactive comparison widget - PROPER MARIMO PATTERN
    comparison_choice = mo.ui.radio(
        options=["Traditional Programming", "AI-Assisted Programming"],
        value="Traditional Programming",
        label="Choose an approach to see how it works:"
    )
    
    mo.vstack([
        mo.md("**Compare Programming Approaches:**"),
        comparison_choice
    ])
    return comparison_choice


@app.cell
def __(comparison_choice, mo):
    # Response to comparison choice - PROPER CONDITIONAL PATTERN
    if comparison_choice.value == "Traditional Programming":
        content = mo.md("""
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
            if principal <= 0 or rate < 0 or time < 0:
                raise ValueError("Invalid input values")
            amount = principal * (1 + rate/compound_freq) ** (compound_freq * time)
            return round(amount, 2)
        ```
        """)
    else:
        content = mo.md("""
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
            if principal <= 0:
                raise ValueError("Principal must be positive")
            if rate < 0:
                raise ValueError("Interest rate cannot be negative")
            # ... more validation and implementation
        ```
        """)
    
    content
    return


@app.cell
def __(mo):
    # Learning check section
    mo.md("""
    ## Interactive Learning Check

    Based on what you've seen, what's the main advantage of AI-assisted programming?
    """)
    return


@app.cell
def __(mo):
    # Quiz widget - PROPER BUTTON PATTERN
    quiz_1 = mo.ui.radio(
        options=[
            "AI writes perfect code without errors",
            "You don't need to understand programming concepts",
            "You can focus on problem-solving while AI handles syntax and implementation",
            "AI is always faster than human programmers"
        ],
        label="Select the best answer:"
    )
    
    mo.vstack([quiz_1])
    return quiz_1


@app.cell
def __(mo, quiz_1):
    # Quiz feedback - PROPER CONDITIONAL RESPONSE
    if quiz_1.value:
        if "focus on problem-solving" in quiz_1.value:
            feedback = mo.md("✅ **Correct!** AI-assisted programming lets you focus on the 'what' while AI helps with the 'how'.")
        else:
            feedback = mo.md("❌ **Not quite.** AI is a powerful tool, but you still need to understand concepts and verify the code works correctly.")
    else:
        feedback = mo.md("*Select an answer above to see feedback*")
        
    feedback
    return


@app.cell
def __(mo, platform, sys):
    # System information display
    system_info = f"""
    **Your System Information:**
    - Operating System: {platform.system()} {platform.release()}
    - Python Version: {sys.version.split()[0]}
    - Architecture: {platform.machine()}
    """
    
    mo.vstack([
        mo.md("---\n## Installing Claude Code\n\nLet's get Claude Code set up on your system. Follow along with this interactive installation guide.\n\n### System Requirements Check"),
        mo.md(system_info)
    ])
    return


@app.cell
def __(mo):
    # Installation checklist - PROPER FORM PATTERN using batch
    installation_form = (
        mo.md("""
        **Installation Prerequisites Checklist:**
        
        Node.js 18+: {nodejs_installed}
        
        npm configured: {npm_configured}
        
        Git installed: {git_installed}
        
        Internet connection: {internet_connection}
        
        Anthropic account: {anthropic_account}
        """)
        .batch(
            nodejs_installed=mo.ui.checkbox(label="Node.js 18+ installed"),
            npm_configured=mo.ui.checkbox(label="npm properly configured (no sudo required)"),
            git_installed=mo.ui.checkbox(label="Git version control installed"),
            internet_connection=mo.ui.checkbox(label="Active internet connection"),
            anthropic_account=mo.ui.checkbox(label="Anthropic account created")
        )
    )
    
    installation_form
    return installation_form


@app.cell
def __(installation_form, mo):
    # Installation progress - PROPER FORM HANDLING
    if installation_form.value:
        completed_steps = sum(installation_form.value.values())
        total_steps = len(installation_form.value)
        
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
        
        content = mo.md(f"{progress_bar}\n\n{status}\n\n{next_steps}")
    else:
        content = mo.md("*Complete the checklist above to see your progress*")
    
    content
    return


@app.cell
def __(mo):
    # Terminal simulator section
    mo.md("""
    ## Claude Code Command Simulator

    Practice using Claude Code commands in this safe simulator before using the real tool.
    """)
    return


@app.cell
def __(mo):
    # Terminal simulator - PROPER WIDGET PATTERN
    terminal_input = mo.ui.text_area(
        placeholder="Try typing: claude --help",
        label="Terminal Command:",
        full_width=True
    )
    
    execute_button = mo.ui.button(
        value=0,
        on_click=lambda v: v + 1,
        label="Execute Command", 
        kind="success"
    )
    
    mo.hstack([terminal_input, execute_button], gap=2)
    return execute_button, terminal_input


@app.cell
def __(execute_button, mo, terminal_input):
    # Terminal output - PROPER BUTTON RESPONSE PATTERN
    if execute_button.value > 0 and terminal_input.value:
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
        
        result = mo.md(f"""
        **Terminal Output:**
        ```
        $ {terminal_input.value}
        {output}
        ```
        """)
    else:
        result = mo.md("*Enter a command above and click Execute to see the output*")
    
    result
    return


@app.cell
def __(mo):
    # First AI code section
    mo.md("""
    ## Your First AI-Assisted Python Code

    Let's write your first Python program with AI assistance! We'll create a simple greeting program.
    """)
    return


@app.cell
def __(mo):
    # User input widgets - PROPER WIDGET PATTERN
    user_name = mo.ui.text(
        placeholder="Enter your name",
        label="What's your name?"
    )
    
    favorite_language = mo.ui.dropdown(
        options=["Python", "JavaScript", "Java", "C++", "Go", "Rust"],
        value="Python",
        label="What's your favorite programming language?"
    )
    
    mo.vstack([user_name, favorite_language], gap=2)
    return favorite_language, user_name


@app.cell
def __(favorite_language, mo, user_name):
    # Code generation - SIMPLIFIED PATTERN
    if user_name.value and favorite_language.value:
        # Simple, clean code generation without complex f-strings
        user_greeting = f"Hello, {user_name.value}! Welcome to the world of {favorite_language.value} programming! Let's code together! 🚀"
        
        generated_code = f'''def create_personalized_greeting(name, language):
    """Create a personalized greeting for a programmer"""
    greetings = {{
        "Python": "Welcome to clean, readable code!",
        "JavaScript": "Ready to build web experiences!",
        "Java": "Object-oriented excellence awaits!",
        "C++": "Low-level control ahead!",
        "Go": "Concurrent programming made simple!",
        "Rust": "Memory safety without garbage collection!"
    }}
    
    greeting = greetings.get(language, "Happy coding!")
    return f"Hello, {{name}}! {{greeting}} Let's code together! 🚀"

# Generate your personalized greeting
my_greeting = create_personalized_greeting("{user_name.value}", "{favorite_language.value}")
print(my_greeting)'''
        
        content = mo.vstack([
            mo.md("**AI-Generated Code** (simulated Claude Code output):"),
            mo.code(generated_code, language="python"),
            mo.md("**Output:**"),
            mo.code(user_greeting, language="text")
        ])
        
    else:
        content = mo.md("*Enter your name and select a language above to see the generated code*")
    
    content
    return


@app.cell
def __(mo):
    # Code explanation using tabs - PROPER TABS PATTERN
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
        \"\"\"Create a personalized greeting for a programmer\"\"\"
        ```

        **What it does**: Documents what the function does

        **Why it's good**: Good documentation helps others understand the code
        """),

        "Data Structure": mo.md("""
        ```python
        greetings = {
            "Python": "Welcome to clean, readable code!",
            "JavaScript": "Ready to build web experiences!",
            # ... more languages
        }
        ```

        **What it does**: Creates a dictionary mapping languages to messages

        **Why it's good**: Data structures make code flexible and easy to extend
        """),

        "String Formatting": mo.md("""
        ```python
        return f"Hello, {name}! {greeting} Let's code together! 🚀"
        ```

        **What it does**: Uses f-string formatting to create a personalized message

        **Why it's good**: F-strings are the modern, readable way to format strings
        """)
    })
    
    mo.vstack([
        mo.md("## Understanding the Generated Code\n\nLet's break down what the AI created for us:"),
        code_explanation
    ])
    return code_explanation


@app.cell
def __(mo):
    # When to use AI section
    scenarios_data = [
        ("Learning a new concept", "ai", "AI provides personalized explanations"),
        ("Writing boilerplate code", "ai", "AI generates clean templates"),
        ("Understanding errors", "both", "AI explains, community provides solutions"),
        ("Learning debugging", "traditional", "Manual debugging builds skills"),
        ("Complex algorithms", "both", "AI for approach, manual for optimization")
    ]
    
    scenario_selector = mo.ui.dropdown(
        options=[scenario[0] for scenario in scenarios_data],
        label="Select a programming scenario:",
        value=scenarios_data[0][0]
    )
    
    mo.vstack([
        mo.md("""
        ## When to Use AI vs Traditional Programming

        Understanding when to leverage AI assistance is crucial for becoming an effective programmer.
        """),
        scenario_selector
    ])
    return scenario_selector, scenarios_data


@app.cell
def __(mo, scenario_selector, scenarios_data):
    # Scenario recommendations - CLEAN LOOKUP PATTERN
    if scenario_selector.value:
        selected_scenario = next((s for s in scenarios_data if s[0] == scenario_selector.value), None)
        
        if selected_scenario:
            scenario_name, best_approach, reason = selected_scenario
            
            if best_approach == "ai":
                recommendation = "🤖 **Use AI Assistance**"
                color = "green"
            elif best_approach == "traditional":
                recommendation = "👨‍💻 **Use Traditional Methods**"
                color = "orange"
            else:
                recommendation = "🔄 **Use Both Approaches**"
                color = "blue"
            
            content = mo.md(f"""
            ### {scenario_name}
            
            {recommendation}
            
            **Why**: {reason}
            """)
        else:
            content = mo.md("*Select a scenario to see the recommendation*")
    else:
        content = mo.md("*Select a scenario above to see the recommendation*")
        
    content
    return


@app.cell
def __(mo):
    # Practice project section
    mo.md("""
    ## Practice: Your First AI-Assisted Project

    Let's practice what you've learned by creating a simple Python program with AI assistance.
    """)
    return


@app.cell
def __(mo):
    # Project input - SIMPLE PATTERN
    project_prompt = mo.ui.text_area(
        placeholder="Describe what you want to create (e.g., 'a program that converts temperatures')",
        label="What would you like to build?",
        full_width=True,
        rows=3
    )
    
    generate_button = mo.ui.button(
        value=0,
        on_click=lambda v: v + 1,
        label="Generate Code with AI",
        kind="success"
    )
    
    mo.vstack([project_prompt, generate_button], gap=2)
    return generate_button, project_prompt


@app.cell
def __(generate_button, mo, project_prompt):
    # Code generation response - SIMPLIFIED LOGIC
    if generate_button.value > 0 and project_prompt.value:
        prompt_text = project_prompt.value.lower()
        
        if "temperature" in prompt_text and "convert" in prompt_text:
            code = '''def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

def temperature_converter():
    """Interactive temperature converter"""
    print("Temperature Converter")
    choice = input("1. C to F  2. F to C: ")
    
    if choice == "1":
        celsius = float(input("Enter Celsius: "))
        print(f"{celsius}°C = {celsius_to_fahrenheit(celsius):.2f}°F")
    elif choice == "2":
        fahrenheit = float(input("Enter Fahrenheit: "))
        print(f"{fahrenheit}°F = {fahrenheit_to_celsius(fahrenheit):.2f}°C")

if __name__ == "__main__":
    temperature_converter()'''
        else:
            code = f'''def main():
    """Main program for: {project_prompt.value}"""
    print("Welcome to your AI-generated program!")
    user_input = input("Enter some data: ")
    result = process_data(user_input)
    print(f"Result: {result}")

def process_data(data):
    """Process the input data"""
    return f"Processed: {data}"

if __name__ == "__main__":
    main()'''
        
        content = mo.vstack([
            mo.md("**AI-Generated Code** (simulated Claude Code output):"),
            mo.code(code, language="python"),
            mo.md("""
            ### Code Analysis
            Notice how the AI:
            - ✅ Created well-documented functions
            - ✅ Added error handling where appropriate
            - ✅ Included a main program structure
            - ✅ Used descriptive variable names
            - ✅ Followed Python best practices
            """)
        ])
        
    else:
        content = mo.md("*Enter a project description above and click Generate Code to see the AI output*")
    
    content
    return


@app.cell
def __(mo):
    # Self-assessment - PROPER FORM BATCH PATTERN
    assessment_form = (
        mo.md("""
        ## Module Summary and Self-Assessment

        **Check off what you've mastered:**
        
        I understand AI-assisted programming: {understand_ai}
        
        I know how to install Claude Code: {know_installation}
        
        I can use basic Claude Code commands: {basic_commands}
        
        I understand when to use AI vs traditional methods: {when_to_use}
        
        I can read AI-generated Python code: {can_read_code}
        
        I'm ready for Python fundamentals: {ready_next}
        """)
        .batch(
            understand_ai=mo.ui.checkbox(label="I understand what AI-assisted programming is"),
            know_installation=mo.ui.checkbox(label="I know how to install Claude Code"),
            basic_commands=mo.ui.checkbox(label="I can use basic Claude Code commands"),
            when_to_use=mo.ui.checkbox(label="I understand when to use AI vs traditional methods"),
            can_read_code=mo.ui.checkbox(label="I can read and understand AI-generated Python code"),
            ready_next=mo.ui.checkbox(label="I'm ready to move on to Python fundamentals")
        )
    )
    
    assessment_form
    return assessment_form


@app.cell
def __(assessment_form, mo):
    # Assessment results - CLEAN CALCULATION
    if assessment_form.value:
        completed = sum(assessment_form.value.values())
        total = len(assessment_form.value)
        mastery_percentage = (completed / total) * 100
        
        if mastery_percentage >= 80:
            status = "🎉 **Excellent!** You're ready for Module 2"
        elif mastery_percentage >= 60:
            status = "👍 **Good progress!** Review any unchecked areas before continuing"
        else:
            status = "📚 **Keep learning!** Revisit the concepts you haven't mastered"
        
        content = mo.md(f"""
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
        content = mo.md("*Complete the self-assessment above to see your progress*")
    
    content
    return


@app.cell
def __(mo):
    # Resources and conclusion
    mo.md("""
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
    """)
    return


if __name__ == "__main__":
    app.run()