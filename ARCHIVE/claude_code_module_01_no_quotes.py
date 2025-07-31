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
        "# Module 1: Welcome to AI-Assisted Programming\n\n" +
        "Welcome to the future of programming! You're about to learn Python using Claude Code, an AI assistant that transforms how we write software.\n\n" +
        "## What You'll Learn Today\n" +
        "✅ What Claude Code is and how it works\n" +
        "✅ Install and configure Claude Code\n" +
        "✅ Write your first AI-assisted Python code\n" +
        "✅ Understand when to use AI vs traditional programming\n\n" +
        "---"
    )
    return


@app.cell
def __(mo):
    # Understanding AI-Assisted Programming
    mo.md(
        "## Understanding AI-Assisted Programming\n\n" +
        "Traditional programming requires you to know syntax, libraries, and patterns. AI-assisted programming lets you focus on **what** you want to accomplish while the AI helps with **how** to code it.\n\n" +
        "### The Old Way vs The New Way"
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
        comparison_content = mo.md(
            "### Traditional Programming Approach\n\n" +
            "**Task**: Create a function to calculate compound interest\n\n" +
            "**Process**:\n" +
            "1. Research mathematical formula\n" +
            "2. Learn Python function syntax\n" +
            "3. Understand parameter passing\n" +
            "4. Handle edge cases\n" +
            "5. Write documentation\n" +
            "6. Create test cases\n\n" +
            "**Time**: 30-60 minutes for a beginner\n\n" +
            "```python\n" +
            "def compound_interest(principal, rate, time, compound_freq=12):\n" +
            "    if principal <= 0 or rate < 0 or time < 0:\n" +
            "        raise ValueError(\"Invalid input values\")\n" +
            "    amount = principal * (1 + rate/compound_freq) ** (compound_freq * time)\n" +
            "    return round(amount, 2)\n" +
            "```"
        )
    else:
        comparison_content = mo.md(
            "### AI-Assisted Programming Approach\n\n" +
            "**Task**: Create a function to calculate compound interest\n\n" +
            "**Process**:\n" +
            "1. Ask Claude Code: \"Create a Python function to calculate compound interest\"\n" +
            "2. Review and understand the generated code\n" +
            "3. Test and refine if needed\n\n" +
            "**Time**: 2-5 minutes\n\n" +
            "**Your prompt**: `create a Python function to calculate compound interest with proper error handling and documentation`\n\n" +
            "**Claude Code generates**:\n" +
            "```python\n" +
            "def compound_interest(principal, rate, time, compound_freq=12):\n" +
            "    if principal <= 0:\n" +
            "        raise ValueError(\"Principal must be positive\")\n" +
            "    if rate < 0:\n" +
            "        raise ValueError(\"Interest rate cannot be negative\")\n" +
            "    # ... more validation and implementation\n" +
            "```"
        )
    
    comparison_content
    return


@app.cell
def __(mo):
    # Learning check section
    mo.md(
        "## Interactive Learning Check\n\n" +
        "Based on what you've seen, what's the main advantage of AI-assisted programming?"
    )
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
    system_info = (
        "**Your System Information:**\n" +
        f"- Operating System: {platform.system()} {platform.release()}\n" +
        f"- Python Version: {sys.version.split()[0]}\n" +
        f"- Architecture: {platform.machine()}"
    )
    
    mo.vstack([
        mo.md("---\n## Installing Claude Code\n\nLet's get Claude Code set up on your system. Follow along with this interactive installation guide.\n\n### System Requirements Check"),
        mo.md(system_info)
    ])
    return


@app.cell
def __(mo):
    # Installation checklist - PROPER FORM PATTERN using batch
    installation_form = (
        mo.md(
            "**Installation Prerequisites Checklist:**\n\n" +
            "Node.js 18+: {nodejs_installed}\n\n" +
            "npm configured: {npm_configured}\n\n" +
            "Git installed: {git_installed}\n\n" +
            "Internet connection: {internet_connection}\n\n" +
            "Anthropic account: {anthropic_account}"
        )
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
            install_status = "🎉 **Ready to install Claude Code!**"
            next_steps = (
                "### Installation Commands\n\n" +
                "Run these commands in your terminal:\n\n" +
                "```bash\n" +
                "# Configure npm (prevents permission issues)\n" +
                "mkdir -p ~/.npm-global\n" +
                "npm config set prefix ~/.npm-global\n" +
                "echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.bashrc\n" +
                "source ~/.bashrc\n\n" +
                "# Install Claude Code\n" +
                "npm install -g @anthropic-ai/claude-code\n\n" +
                "# Verify installation\n" +
                "claude --version\n" +
                "claude doctor\n" +
                "```"
            )
        elif completed_steps >= 3:
            install_status = "⚠️ **Almost ready** - complete the remaining steps"
            next_steps = ""
        else:
            install_status = "❌ **Not ready yet** - please complete the prerequisites"
            next_steps = ""
        
        install_content = mo.md(f"{progress_bar}\n\n{install_status}\n\n{next_steps}")
    else:
        install_content = mo.md("*Complete the checklist above to see your progress*")
    
    install_content
    return


@app.cell
def __(mo):
    # Terminal simulator section
    mo.md(
        "## Claude Code Command Simulator\n\n" +
        "Practice using Claude Code commands in this safe simulator before using the real tool."
    )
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
            output = (
                "Claude Code - AI-powered coding assistant\n\n" +
                "Usage: claude [options] [prompt]\n\n" +
                "Options:\n" +
                "  --version, -v     Show version number\n" +
                "  --print, -p       Print mode - execute and exit\n" +
                "  --continue, -c    Continue previous conversation\n" +
                "  --resume, -r      Resume specific conversation\n" +
                "  --help, -h        Show this help message\n\n" +
                "Interactive Commands (inside claude session):\n" +
                "  /clear            Clear conversation history\n" +
                "  /exit             End current session\n" +
                "  /help             Show available commands\n" +
                "  /status           Show account and usage info"
            )
        elif command == "claude --version":
            output = "Claude Code version 2.1.4"
        elif command == "claude doctor":
            output = (
                "🔍 Claude Code Health Check\n\n" +
                "✅ Node.js: v20.11.0 (OK)\n" +
                "✅ npm: v10.2.4 (OK)\n" +
                "✅ Internet connection: Active\n" +
                "✅ Authentication: Valid token\n" +
                "✅ Claude API: Accessible\n\n" +
                "All systems operational! 🚀"
            )
        elif command == "claude":
            output = (
                "Welcome to Claude Code! 🤖\n\n" +
                "Type your request in natural language and I'll help you code.\n" +
                "Use /help for available commands, /exit to quit.\n\n" +
                "claude> _"
            )
        else:
            output = f"Command not recognized: {terminal_input.value}\nTry: claude --help"
        
        result = mo.md(
            "**Terminal Output:**\n" +
            "```\n" +
            f"$ {terminal_input.value}\n" +
            f"{output}\n" +
            "```"
        )
    else:
        result = mo.md("*Enter a command above and click Execute to see the output*")
    
    result
    return


@app.cell
def __(mo):
    # First AI code section
    mo.md(
        "## Your First AI-Assisted Python Code\n\n" +
        "Let's write your first Python program with AI assistance! We'll create a simple greeting program."
    )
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
        
        generated_code = (
            "def create_personalized_greeting(name, language):\n" +
            "    \"\"\"Create a personalized greeting for a programmer\"\"\"\n" +
            "    greetings = {\n" +
            "        \"Python\": \"Welcome to clean, readable code!\",\n" +
            "        \"JavaScript\": \"Ready to build web experiences!\",\n" +
            "        \"Java\": \"Object-oriented excellence awaits!\",\n" +
            "        \"C++\": \"Low-level control ahead!\",\n" +
            "        \"Go\": \"Concurrent programming made simple!\",\n" +
            "        \"Rust\": \"Memory safety without garbage collection!\"\n" +
            "    }\n" +
            "    \n" +
            "    greeting = greetings.get(language, \"Happy coding!\")\n" +
            "    return f\"Hello, {name}! {greeting} Let's code together! 🚀\"\n\n" +
            "# Generate your personalized greeting\n" +
            f"my_greeting = create_personalized_greeting(\"{user_name.value}\", \"{favorite_language.value}\")\n" +
            "print(my_greeting)"
        )
        
        code_content = mo.vstack([
            mo.md("**AI-Generated Code** (simulated Claude Code output):\n\n```python\n" + generated_code + "\n```"),
            mo.md("**Output:**\n\n```\n" + user_greeting + "\n```")
        ])
        
    else:
        code_content = mo.md("*Enter your name and select a language above to see the generated code*")
    
    code_content
    return


@app.cell
def __(mo):
    # Code explanation using tabs - PROPER TABS PATTERN
    code_explanation = mo.ui.tabs({
        "Function Definition": mo.md(
            "```python\n" +
            "def create_personalized_greeting(name, language):\n" +
            "```\n\n" +
            "**What it does**: Defines a function that takes two parameters\n" +
            "- `name`: The person's name (string)\n" +
            "- `language`: Their favorite programming language (string)\n\n" +
            "**Why it's good**: Functions make code reusable and organized"
        ),

        "Documentation": mo.md(
            "```python\n" +
            "\"\"\"Create a personalized greeting for a programmer\"\"\"\n" +
            "```\n\n" +
            "**What it does**: Documents what the function does\n\n" +
            "**Why it's good**: Good documentation helps others understand the code"
        ),

        "Data Structure": mo.md(
            "```python\n" +
            "greetings = {\n" +
            "    \"Python\": \"Welcome to clean, readable code!\",\n" +
            "    \"JavaScript\": \"Ready to build web experiences!\",\n" +
            "    # ... more languages\n" +
            "}\n" +
            "```\n\n" +
            "**What it does**: Creates a dictionary mapping languages to messages\n\n" +
            "**Why it's good**: Data structures make code flexible and easy to extend"
        ),

        "String Formatting": mo.md(
            "```python\n" +
            "return f\"Hello, {name}! {greeting} Let's code together! 🚀\"\n" +
            "```\n\n" +
            "**What it does**: Uses f-string formatting to create a personalized message\n\n" +
            "**Why it's good**: F-strings are the modern, readable way to format strings"
        )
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
        mo.md(
            "## When to Use AI vs Traditional Programming\n\n" +
            "Understanding when to leverage AI assistance is crucial for becoming an effective programmer."
        ),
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
            
            scenario_content = mo.md(
                f"### {scenario_name}\n\n" +
                f"{recommendation}\n\n" +
                f"**Why**: {reason}"
            )
        else:
            scenario_content = mo.md("*Select a scenario to see the recommendation*")
    else:
        scenario_content = mo.md("*Select a scenario above to see the recommendation*")
        
    scenario_content
    return


@app.cell
def __(mo):
    # Practice project section
    mo.md(
        "## Practice: Your First AI-Assisted Project\n\n" +
        "Let's practice what you've learned by creating a simple Python program with AI assistance."
    )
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
            code = (
                "def celsius_to_fahrenheit(celsius):\n" +
                "    \"\"\"Convert Celsius to Fahrenheit\"\"\"\n" +
                "    return (celsius * 9/5) + 32\n\n" +
                "def fahrenheit_to_celsius(fahrenheit):\n" +
                "    \"\"\"Convert Fahrenheit to Celsius\"\"\"\n" +
                "    return (fahrenheit - 32) * 5/9\n\n" +
                "def temperature_converter():\n" +
                "    \"\"\"Interactive temperature converter\"\"\"\n" +
                "    print(\"Temperature Converter\")\n" +
                "    choice = input(\"1. C to F  2. F to C: \")\n" +
                "    \n" +
                "    if choice == \"1\":\n" +
                "        celsius = float(input(\"Enter Celsius: \"))\n" +
                "        print(f\"{celsius}°C = {celsius_to_fahrenheit(celsius):.2f}°F\")\n" +
                "    elif choice == \"2\":\n" +
                "        fahrenheit = float(input(\"Enter Fahrenheit: \"))\n" +
                "        print(f\"{fahrenheit}°F = {fahrenheit_to_celsius(fahrenheit):.2f}°C\")\n\n" +
                "if __name__ == \"__main__\":\n" +
                "    temperature_converter()"
            )
        else:
            code = (
                "def main():\n" +
                f"    \"\"\"Main program for: {project_prompt.value}\"\"\"\n" +
                "    print(\"Welcome to your AI-generated program!\")\n" +
                "    user_input = input(\"Enter some data: \")\n" +
                "    result = process_data(user_input)\n" +
                "    print(f\"Result: {result}\")\n\n" +
                "def process_data(data):\n" +
                "    \"\"\"Process the input data\"\"\"\n" +
                "    return f\"Processed: {data}\"\n\n" +
                "if __name__ == \"__main__\":\n" +
                "    main()"
            )
        
        project_content = mo.vstack([
            mo.md("**AI-Generated Code** (simulated Claude Code output):\n\n```python\n" + code + "\n```"),
            mo.md(
                "### Code Analysis\n" +
                "Notice how the AI:\n" +
                "- ✅ Created well-documented functions\n" +
                "- ✅ Added error handling where appropriate\n" +
                "- ✅ Included a main program structure\n" +
                "- ✅ Used descriptive variable names\n" +
                "- ✅ Followed Python best practices"
            )
        ])
        
    else:
        project_content = mo.md("*Enter a project description above and click Generate Code to see the AI output*")
    
    project_content
    return


@app.cell
def __(mo):
    # Self-assessment - PROPER FORM BATCH PATTERN
    assessment_form = (
        mo.md(
            "## Module Summary and Self-Assessment\n\n" +
            "**Check off what you've mastered:**\n\n" +
            "I understand AI-assisted programming: {understand_ai}\n\n" +
            "I know how to install Claude Code: {know_installation}\n\n" +
            "I can use basic Claude Code commands: {basic_commands}\n\n" +
            "I understand when to use AI vs traditional methods: {when_to_use}\n\n" +
            "I can read AI-generated Python code: {can_read_code}\n\n" +
            "I'm ready for Python fundamentals: {ready_next}"
        )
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
            assessment_status = "🎉 **Excellent!** You're ready for Module 2"
        elif mastery_percentage >= 60:
            assessment_status = "👍 **Good progress!** Review any unchecked areas before continuing"
        else:
            assessment_status = "📚 **Keep learning!** Revisit the concepts you haven't mastered"
        
        assessment_content = mo.md(
            f"**Mastery Level**: {mastery_percentage:.0f}% ({completed}/{total})\n\n" +
            f"{assessment_status}\n\n" +
            "### What's Next?\n" +
            "In **Module 2: Python Fundamentals with AI Assistance**, you'll learn:\n" +
            "- Variables and data types\n" +
            "- Basic operations and expressions\n" +
            "- Effective prompting strategies\n" +
            "- Debugging with AI help\n" +
            "- Building your first real Python programs"
        )
    else:
        assessment_content = mo.md("*Complete the self-assessment above to see your progress*")
    
    assessment_content
    return


@app.cell
def __(mo):
    # Resources and conclusion
    mo.md(
        "## Additional Resources\n\n" +
        "### Official Documentation\n" +
        "- [Claude Code Documentation](https://docs.anthropic.com/claude-code) - Official guide and reference\n" +
        "- [Python.org](https://python.org) - Official Python documentation\n\n" +
        "### Practice Opportunities\n" +
        "- Set up Claude Code on your local machine\n" +
        "- Try the temperature converter example\n" +
        "- Experiment with different prompting styles\n\n" +
        "### Community Support\n" +
        "- Claude Code Discord community\n" +
        "- Stack Overflow for Python questions\n" +
        "- GitHub for code examples and projects\n\n" +
        "---\n\n" +
        "**Ready to continue?** Proceed to **Module 2: Python Fundamentals with AI Assistance**"
    )
    return


if __name__ == "__main__":
    app.run()