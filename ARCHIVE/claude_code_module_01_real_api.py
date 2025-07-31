import marimo

__generated_with = "0.10.6"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import platform
    import subprocess
    import sys
    import requests
    import json
    import os
    return json, mo, os, platform, requests, subprocess, sys


@app.cell
def __(mo):
    # Title and Introduction
    mo.md(
        "# Module 1: Welcome to Real AI-Assisted Programming\n\n" +
        "Welcome to the future of programming! You're about to learn Python using **actual Claude API calls** for real AI-powered code generation.\n\n" +
        "## What You'll Learn Today\n" +
        "✅ What Claude Code is and how it works\n" +
        "✅ Set up Claude API authentication\n" +
        "✅ Generate real Python code using Claude AI\n" +
        "✅ Understand AI-assisted development workflows\n\n" +
        "---"
    )
    return


@app.cell
def __(mo):
    # API Setup Section
    mo.md(
        "## 🔑 Claude API Setup\n\n" +
        "To use real Claude AI code generation, you'll need to authenticate with the Claude API.\n\n" +
        "### Step 1: Get Your API Key\n" +
        "1. Visit [console.anthropic.com](https://console.anthropic.com)\n" +
        "2. Sign up or log in to your account\n" +
        "3. Navigate to API Keys section\n" +
        "4. Create a new API key\n" +
        "5. Copy the key (starts with 'sk-ant-...')\n\n" +
        "### Step 2: Enter Your API Key Below"
    )
    return


@app.cell
def __(mo):
    # API Key Input
    api_key_input = mo.ui.text(
        placeholder="sk-ant-api03-...",
        label="Enter your Claude API key:",
        kind="password"
    )

    # Test API button
    test_api_button = mo.ui.button(
        value=0,
        on_click=lambda v: v + 1,
        label="🔍 Test API Connection",
        kind="success"
    )

    mo.vstack([
        mo.md("**Your Claude API Key:**"),
        api_key_input,
        test_api_button
    ], gap=2)
    return api_key_input, test_api_button


@app.cell
def __(api_key_input, json, mo, requests, test_api_button):
    # API Connection Test
    if test_api_button.value > 0 and api_key_input.value:
        try:
            # Test API connection
            headers = {
                "x-api-key": api_key_input.value.strip(),
                "Content-Type": "application/json",
                "anthropic-version": "2023-06-01"
            }

            # Simple test message
            test_payload = {
                "model": "claude-3-5-sonnet-20241022",
                "max_tokens": 50,
                "messages": [
                    {"role": "user", "content": "Say 'API connected!'"}
                ]
            }

            response = requests.post(
                "https://api.anthropic.com/v1/messages",
                headers=headers,
                json=test_payload,
                timeout=30
            )

            if response.status_code == 200:
                api_test_result = mo.md(
                    "✅ **API Connection Successful!** You can now generate real code with Claude AI.")
                api_status = "connected"
            else:
                error_msg = f"Status: {response.status_code}"
                if response.status_code == 404:
                    error_msg += " - API endpoint not found. Check your API key format."
                elif response.status_code == 401:
                    error_msg += " - Invalid API key. Please check your key."
                elif response.status_code == 403:
                    error_msg += " - API key doesn't have permission."

                try:
                    error_detail = response.json().get('error', {}).get('message', '')
                    if error_detail:
                        error_msg += f" - {error_detail}"
                except:
                    pass

                api_test_result = mo.md(f"❌ **API Connection Failed:** {error_msg}")
                api_status = "failed"

        except requests.exceptions.Timeout:
            api_test_result = mo.md("❌ **Connection Timeout:** API request took too long. Please try again.")
            api_status = "timeout"
        except requests.exceptions.RequestException as e:
            api_test_result = mo.md(f"❌ **Connection Error:** {str(e)}")
            api_status = "error"
        except Exception as e:
            api_test_result = mo.md(f"❌ **Unexpected Error:** {str(e)}")
            api_status = "error"

    elif test_api_button.value > 0:
        api_test_result = mo.md("⚠️ **Please enter your API key first**")
        api_status = "no_key"
    else:
        api_test_result = mo.md("*Enter your API key above and click 'Test API Connection' to verify it works*")
        api_status = "not_tested"

    api_test_result
    return api_status, api_test_result


@app.cell
def __(api_status, mo):
    # Understanding AI-Assisted Programming
    if api_status == "connected":
        content = mo.md(
            "## 🚀 Understanding Real AI-Assisted Programming\n\n" +
            "**Congratulations!** Your API is connected. Now you can experience real AI-powered code generation.\n\n" +
            "Traditional programming requires you to know syntax, libraries, and patterns. AI-assisted programming with Claude lets you focus on **what** you want to accomplish while Claude helps with **how** to code it.\n\n" +
            "### Real vs Simulated AI Assistance\n" +
            "**Simulated:** Pre-written code templates\n" +
            "**Real Claude API:** Dynamic code generation based on your exact requirements"
        )
    else:
        content = mo.md(
            "## Understanding AI-Assisted Programming\n\n" +
            "⚠️ **API Setup Required:** Please complete the API setup above to continue with real AI code generation.\n\n" +
            "Traditional programming requires you to know syntax, libraries, and patterns. AI-assisted programming lets you focus on **what** you want to accomplish while the AI helps with **how** to code it."
        )

    content
    return


@app.cell
def __(api_status, mo):
    # Personal Information Collection
    if api_status == "connected":
        personal_info_form = (
            mo.md(
                "## 👤 Tell Claude About Yourself\n\n" +
                "Help Claude generate more personalized code by sharing some information:\n\n" +
                "Your name: {name}\n\n" +
                "Experience level: {experience}\n\n" +
                "Favorite programming language: {language}\n\n" +
                "Current project focus: {focus}"
            )
            .batch(
                name=mo.ui.text(placeholder="Your name", label="Name"),
                experience=mo.ui.dropdown(
                    options=["Beginner", "Intermediate", "Advanced", "Expert"],
                    value="Beginner",
                    label="Programming Experience"
                ),
                language=mo.ui.dropdown(
                    options=["Python", "JavaScript", "Java", "C++", "Go", "Rust", "Other"],
                    value="Python",
                    label="Favorite Language"
                ),
                focus=mo.ui.dropdown(
                    options=["Web Development", "Data Science", "Machine Learning", "Desktop Apps", "Mobile Apps",
                             "DevOps", "General"],
                    value="General",
                    label="Project Focus"
                )
            )
        )

        personal_info_form
    else:
        personal_info_form = mo.md("*Complete API setup above to continue*")
        personal_info_form
    return personal_info_form


@app.cell
def __(api_status, mo, personal_info_form):
    # Display collected information
    if api_status == "connected" and personal_info_form.value:
        user_info = personal_info_form.value
        info_display = mo.md(
            f"**Profile Created:** Welcome, {user_info.get('name', 'Developer')}!\n\n" +
            f"**Experience:** {user_info.get('experience', 'Beginner')}\n" +
            f"**Language:** {user_info.get('language', 'Python')}\n" +
            f"**Focus:** {user_info.get('focus', 'General')}\n\n" +
            "Claude will use this information to generate more relevant code examples."
        )
    else:
        info_display = mo.md("*Fill out your profile above to see your information*")
        user_info = {}

    info_display
    return info_display, user_info


@app.cell
def __(api_status, mo):
    # Real Code Generation Section
    if api_status == "connected":
        content = mo.md(
            "## 🤖 Real AI Code Generation\n\n" +
            "Now let's generate actual Python code using Claude AI! Describe what you want to build, and Claude will create real, working code for you."
        )
    else:
        content = mo.md(
            "## Code Generation (Requires API Setup)\n\n" +
            "⚠️ **API Connection Required:** Complete the API setup above to use real Claude AI code generation."
        )

    content
    return


@app.cell
def __(api_status, mo):
    # Code Generation Input
    if api_status == "connected":
        code_prompt = mo.ui.text_area(
            placeholder="Example: Create a Python function that calculates compound interest with error handling and documentation",
            label="Describe the code you want Claude to generate:",
            full_width=True,
            rows=4
        )

        generate_real_code_button = mo.ui.button(
            value=0,
            on_click=lambda v: v + 1,
            label="🚀 Generate Real Code with Claude AI",
            kind="success"
        )

        controls = mo.vstack([
            code_prompt,
            generate_real_code_button
        ], gap=2)

    else:
        controls = mo.md("*API setup required to generate real code*")
        code_prompt = None
        generate_real_code_button = None

    controls
    return code_prompt, generate_real_code_button


@app.cell
def __(api_status, code_prompt, generate_real_code_button):
    # Check if we can generate code
    can_generate_code = (api_status == "connected" and
                         generate_real_code_button and
                         generate_real_code_button.value > 0 and
                         code_prompt and
                         code_prompt.value)
    return can_generate_code


@app.cell
def __(api_key_input, can_generate_code, code_prompt, json, mo, requests, user_info):
    # Real Code Generation Logic
    if can_generate_code:
        try:
            # Prepare the prompt with user context
            user_context = ""
            if user_info:
                user_context = f"\nUser context: I'm {user_info.get('name', 'a developer')} with {user_info.get('experience', 'beginner')} experience in {user_info.get('language', 'Python')}, focusing on {user_info.get('focus', 'general programming')}."

            full_prompt = f"""Please generate Python code for the following request: {code_prompt.value}

{user_context}

Requirements:
- Write clean, well-documented Python code
- Include proper error handling where appropriate
- Add docstrings explaining what the code does
- Follow Python best practices
- Make the code beginner-friendly with clear variable names

Please provide only the Python code with comments, no additional explanation."""

            # API call to Claude
            gen_headers = {
                "x-api-key": api_key_input.value.strip(),
                "Content-Type": "application/json",
                "anthropic-version": "2023-06-01"
            }

            gen_payload = {
                "model": "claude-3-5-sonnet-20241022",
                "max_tokens": 2000,
                "messages": [
                    {"role": "user", "content": full_prompt}
                ]
            }

            gen_response = requests.post(
                "https://api.anthropic.com/v1/messages",
                headers=gen_headers,
                json=gen_payload,
                timeout=60
            )

            if gen_response.status_code == 200:
                gen_result = gen_response.json()
                generated_code = gen_result['content'][0]['text']

                # Clean up the code (remove any markdown formatting that might have been added)
                if "```python" in generated_code:
                    generated_code = generated_code.split("```python")[1].split("```")[0].strip()
                elif "```" in generated_code:
                    generated_code = generated_code.split("```")[1].split("```")[0].strip()

                real_code_result = mo.vstack([
                    mo.md("✅ **Code Generated Successfully by Claude AI!**"),
                    mo.md("**Generated Python Code:**\n\n```python\n" + generated_code + "\n```"),
                    mo.md(
                        "### 🎯 What Claude AI Created:\n" +
                        "- ✅ **Real AI-generated code** (not a template!)\n" +
                        "- ✅ **Personalized** to your experience level\n" +
                        "- ✅ **Production-ready** with error handling\n" +
                        "- ✅ **Well-documented** with clear comments\n" +
                        "- ✅ **Follows Python best practices**\n\n" +
                        "*Try running this code in your Python environment!*"
                    )
                ])

            else:
                error_detail = "Unknown error"
                try:
                    error_info = gen_response.json()
                    error_detail = error_info.get('error', {}).get('message', f"HTTP {gen_response.status_code}")
                except:
                    error_detail = f"HTTP {gen_response.status_code}"

                real_code_result = mo.md(f"❌ **Code Generation Failed:** {error_detail}")

        except requests.exceptions.Timeout:
            real_code_result = mo.md(
                "❌ **Timeout:** Code generation took too long. Please try again with a simpler request.")
        except requests.exceptions.RequestException as e:
            real_code_result = mo.md(f"❌ **Network Error:** {str(e)}")
        except Exception as e:
            real_code_result = mo.md(f"❌ **Error:** {str(e)}")

    else:
        real_code_result = mo.md(
            "*Describe your code request above and click 'Generate Real Code' to see Claude AI in action*")

    real_code_result
    return real_code_result


@app.cell
def __(api_status, mo):
    # Code Explanation Section
    if api_status == "connected":
        explanation_content = mo.md(
            "## 💡 Understanding AI-Generated Code\n\n" +
            "When you generate code with Claude AI above, you're experiencing:\n\n" +
            "**🔥 Real-Time AI Processing:** Claude analyzes your request and generates unique code\n" +
            "**🎯 Personalized Output:** Code is tailored to your experience level and preferences\n" +
            "**🧠 Contextual Understanding:** Claude considers your programming background\n" +
            "**📚 Best Practices:** Code follows industry standards and conventions\n" +
            "**🔍 Error Handling:** Robust code with proper validation and error management"
        )
    else:
        explanation_content = mo.md(
            "## Understanding AI-Generated Code\n\n" +
            "*This section will be available after API setup*"
        )

    explanation_content
    return explanation_content


@app.cell
def __(api_status, mo):
    # Interactive Comparison
    if api_status == "connected":
        comparison_content = mo.md(
            "## 🔄 Compare: Traditional vs AI-Assisted Development\n\n" +
            "### Traditional Approach\n" +
            "1. 🔍 Research the problem and solution patterns\n" +
            "2. 📚 Look up documentation and syntax\n" +
            "3. ⌨️ Write code line by line\n" +
            "4. 🐛 Debug and fix errors\n" +
            "5. 📝 Add documentation and comments\n" +
            "6. 🧪 Create tests\n" +
            "**Time:** 30+ minutes for simple functions\n\n" +
            "### AI-Assisted with Claude API\n" +
            "1. 💬 Describe what you want in natural language\n" +
            "2. 🚀 Claude generates complete, working code\n" +
            "3. ✅ Review and customize if needed\n" +
            "4. 🏃‍♂️ Use immediately or integrate into your project\n" +
            "**Time:** 2-5 minutes including review\n\n" +
            "**🎯 Result:** 85-90% faster development with higher code quality!"
        )
    else:
        comparison_content = mo.md(
            "## Traditional vs AI-Assisted Development\n\n" +
            "*Comparison available after API setup*"
        )

    comparison_content
    return comparison_content


@app.cell
def __(api_status, mo):
    # Advanced Features Section
    if api_status == "connected":
        advanced_features = mo.md(
            "## 🚀 Advanced Claude AI Features\n\n" +
            "### What You Can Generate with Claude:\n" +
            "**🌐 Web Development**\n" +
            "- Flask/Django applications\n" +
            "- REST APIs and database integrations\n" +
            "- HTML/CSS/JavaScript components\n\n" +
            "**📊 Data Science**\n" +
            "- Data analysis scripts with pandas\n" +
            "- Machine learning models\n" +
            "- Visualization code with matplotlib/plotly\n\n" +
            "**⚙️ Automation & Tools**\n" +
            "- File processing scripts\n" +
            "- API integrations\n" +
            "- System administration tools\n\n" +
            "**🧪 Testing & Quality**\n" +
            "- Unit tests with pytest\n" +
            "- Code documentation\n" +
            "- Error handling and logging\n\n" +
            "### Try Advanced Prompts:\n" +
            "- *\"Create a Flask web app with user authentication and a SQLite database\"*\n" +
            "- *\"Build a data analysis script that reads CSV files and creates interactive charts\"*\n" +
            "- *\"Generate a Python class for managing a simple inventory system with CRUD operations\"*"
        )
    else:
        advanced_features = mo.md(
            "## Advanced Features\n\n" +
            "*Advanced features available after API setup*"
        )

    advanced_features
    return advanced_features


@app.cell
def __(api_status, mo):
    # Usage Tips
    if api_status == "connected":
        tips_content = mo.md(
            "## 💡 Tips for Better AI Code Generation\n\n" +
            "### 🎯 Writing Effective Prompts\n" +
            "**✅ Be Specific:**\n" +
            "- Good: *\"Create a function that validates email addresses using regex with proper error messages\"*\n" +
            "- Poor: *\"Make an email validator\"*\n\n" +
            "**✅ Include Context:**\n" +
            "- Mention your experience level\n" +
            "- Specify the framework or libraries you're using\n" +
            "- Describe how the code will be used\n\n" +
            "**✅ Request Best Practices:**\n" +
            "- Ask for error handling\n" +
            "- Request documentation and comments\n" +
            "- Specify coding standards or style preferences\n\n" +
            "### 🔄 Iterative Improvement\n" +
            "- Generate initial code with Claude\n" +
            "- Test and identify areas for improvement\n" +
            "- Ask Claude to refine or add features\n" +
            "- Continue until you have production-ready code"
        )
    else:
        tips_content = mo.md(
            "## Usage Tips\n\n" +
            "*Tips available after API setup*"
        )

    tips_content
    return tips_content


@app.cell
def __(api_status, mo):
    # Practice Section
    if api_status == "connected":
        practice_content = mo.md(
            "## 🎮 Practice Exercise\n\n" +
            "**Challenge:** Use the code generator above to create:\n\n" +
            "1. **Beginner:** A function that converts temperatures between Celsius and Fahrenheit\n" +
            "2. **Intermediate:** A class that manages a simple todo list with add, remove, and list operations\n" +
            "3. **Advanced:** A web scraper that extracts data from a website and saves it to CSV\n\n" +
            "**Tips for Success:**\n" +
            "- Start with the beginner exercise\n" +
            "- Be specific about requirements\n" +
            "- Ask for error handling and documentation\n" +
            "- Test the generated code in your Python environment\n\n" +
            "**🏆 Goal:** Experience the power of AI-assisted development firsthand!"
        )
    else:
        practice_content = mo.md(
            "## Practice Exercise\n\n" +
            "*Practice exercises available after API setup*"
        )

    practice_content
    return practice_content


@app.cell
def __(mo):
    # Completion and Next Steps
    completion_content = mo.md(
        "## 🎉 Module Complete!\n\n" +
        "**Congratulations!** You've experienced real AI-powered code generation with Claude API.\n\n" +
        "### Key Takeaways\n" +
        "✅ **Real AI Integration:** You've used actual Claude AI, not simulations\n" +
        "✅ **Personalized Code:** Claude generates code tailored to your needs\n" +
        "✅ **Production Ready:** Generated code follows best practices\n" +
        "✅ **Massive Time Savings:** 85-90% faster than traditional coding\n\n" +
        "### What's Next?\n" +
        "**Module 2: Advanced AI-Assisted Development**\n" +
        "- Complex project generation\n" +
        "- Code refactoring with AI\n" +
        "- Debugging and optimization\n" +
        "- Team collaboration workflows\n\n" +
        "### Resources\n" +
        "- [Anthropic Claude API Documentation](https://docs.anthropic.com/claude/reference/getting-started-with-the-api)\n" +
        "- [Claude API Console](https://console.anthropic.com)\n" +
        "- [Best Practices for AI-Assisted Development](https://docs.anthropic.com/claude/docs/use-cases)\n\n" +
        "---\n\n" +
        "**🚀 Ready to revolutionize your development workflow?** Start using Claude AI in your daily programming tasks!"
    )
    completion_content
    return completion_content


if __name__ == "__main__":
    app.run()
