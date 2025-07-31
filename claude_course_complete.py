import marimo

__generated_with = "0.10.6"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import requests
    import json
    return json, mo, requests


@app.cell
def __():
    # Configuration - Single source of truth
    CONFIG = {
        "model": "claude-3-5-sonnet-20241022",
        "api_version": "2023-06-01",
        "endpoint": "https://api.anthropic.com/v1/messages",
        "max_tokens": 2000,
        "test_tokens": 50
    }
    return CONFIG,


@app.cell
def __(mo):
    # Course Title and Introduction
    title = mo.md(
        "# 🎓 Claude AI Programming Course\n\n" +
        "**Master AI-Assisted Programming with Real Claude API Integration**\n\n" +
        "Learn to build applications that leverage Claude AI for:\n" +
        "- ✨ **Real-time code generation**\n" +
        "- 🧠 **Intelligent problem solving**\n" +
        "- 📚 **Educational code explanations**\n" +
        "- 🛠️ **Production-ready implementations**\n\n" +
        "---"
    )
    title
    return title,


@app.cell
def __(mo):
    # API Setup Section
    api_setup = mo.md(
        "## 🔑 Step 1: Claude API Authentication\n\n" +
        "Get your API key from [console.anthropic.com](https://console.anthropic.com)\n\n" +
        "**Instructions:**\n" +
        "1. Sign up/log in to Anthropic Console\n" +
        "2. Navigate to **API Keys**\n" +
        "3. Create new key (starts with `sk-ant-...`)\n" +
        "4. Enter your key below:"
    )
    api_setup
    return api_setup,


@app.cell
def __(mo):
    # API Key Input with proper Marimo pattern
    api_key_input = mo.ui.text(
        placeholder="sk-ant-api03-...",
        label="🔐 Your Claude API Key:",
        kind="password",
        full_width=True
    )
    
    connection_test_button = mo.ui.button(
        value=0,
        on_click=lambda v: v + 1,
        label="🔍 Test API Connection",
        kind="success"
    )
    
    api_form = mo.vstack([
        api_key_input,
        connection_test_button
    ], gap=2)
    
    api_form
    return api_key_input, connection_test_button


@app.cell
def __(CONFIG, api_key_input, connection_test_button, json, mo, requests):
    # API Connection Testing - Single variable return to avoid position conflicts
    if connection_test_button.value > 0 and api_key_input.value:
        try:
            test_headers = {
                "x-api-key": api_key_input.value.strip(),
                "Content-Type": "application/json",
                "anthropic-version": CONFIG["api_version"]
            }
            
            test_payload = {
                "model": CONFIG["model"],
                "max_tokens": CONFIG["test_tokens"],
                "messages": [{"role": "user", "content": "Say 'API connected successfully!'"}]
            }
            
            test_response = requests.post(
                CONFIG["endpoint"],
                headers=test_headers,
                json=test_payload,
                timeout=30
            )
            
            if test_response.status_code == 200:
                connection_status = "connected"
                status_message = mo.md("✅ **API Connected Successfully!** Ready to generate code with Claude AI.")
            else:
                connection_status = "failed"
                status_message = mo.md(f"❌ **Connection Failed:** HTTP {test_response.status_code}")
                
        except Exception as e:
            connection_status = "error"
            status_message = mo.md(f"❌ **Error:** {str(e)}")
    else:
        connection_status = "not_tested"
        status_message = mo.md("*Enter your API key above and click 'Test API Connection'*")
    
    status_message
    return connection_status,


@app.cell
def __(connection_status, mo):
    # User Profile Collection - Using proper form pattern
    if connection_status == "connected":
        profile_form = (
            mo.md(
                "## 👤 Step 2: Tell Claude About Yourself\n\n" +
                "Help Claude generate personalized code:\n\n" +
                "**Name:** {name}\n\n" +
                "**Programming Experience:** {experience}\n\n" +
                "**Favorite Language:** {language}\n\n" +
                "**Project Focus:** {focus}\n\n" +
                "**Learning Goals:** {goals}"
            )
            .batch(
                name=mo.ui.text(placeholder="Your name", label="Name"),
                experience=mo.ui.dropdown(
                    options=["Beginner", "Intermediate", "Advanced", "Expert"],
                    value="Beginner",
                    label="Experience Level"
                ),
                language=mo.ui.dropdown(
                    options=["Python", "JavaScript", "Java", "C++", "Go", "Rust", "Other"],
                    value="Python",
                    label="Primary Language"
                ),
                focus=mo.ui.dropdown(
                    options=["Web Development", "Data Science", "Machine Learning", "Mobile Apps", "DevOps", "General"],
                    value="General",
                    label="Current Focus"
                ),
                goals=mo.ui.text_area(
                    placeholder="What do you want to learn or build?",
                    label="Learning Goals",
                    rows=2
                )
            )
        )
        profile_form
    else:
        profile_form = mo.md("*Complete API setup above to continue*")
    
    return profile_form,


@app.cell
def __(connection_status, mo, profile_form):
    # Profile Summary Display
    if connection_status == "connected" and hasattr(profile_form, 'value') and profile_form.value:
        user_data = profile_form.value
        profile_summary = mo.md(
            f"### 🎯 Your Learning Profile\n\n" +
            f"**Welcome, {user_data.get('name', 'Developer')}!**\n\n" +
            f"📊 **Experience:** {user_data.get('experience', 'Beginner')}\n" +
            f"💻 **Language:** {user_data.get('language', 'Python')}\n" +
            f"🎯 **Focus:** {user_data.get('focus', 'General')}\n" +
            f"🚀 **Goals:** {user_data.get('goals', 'Learning programming')}\n\n" +
            "Claude will use this information to create personalized code examples."
        )
    else:
        profile_summary = mo.md("*Fill out your profile above to see your personalized learning path*")
        user_data = {}
    
    profile_summary
    return user_data,


@app.cell
def __(connection_status, mo):
    # Code Generation Interface
    if connection_status == "connected":
        code_generation_section = mo.md("## 🤖 Step 3: AI Code Generation\n\nDescribe what you want to build:")
        
        code_request_input = mo.ui.text_area(
            placeholder="Example: Create a Python function that calculates compound interest with error handling and docstrings",
            label="📝 Code Request:",
            rows=4,
            full_width=True
        )
        
        generate_code_button = mo.ui.button(
            value=0,
            on_click=lambda v: v + 1,
            label="🚀 Generate Code with Claude AI",
            kind="success"
        )
        
        code_interface = mo.vstack([
            code_generation_section,
            code_request_input,
            generate_code_button
        ], gap=2)
        
    else:
        code_interface = mo.md("## 🤖 Code Generation\n\n⚠️ **API Connection Required** - Complete steps above")
        code_request_input = mo.ui.text_area(value="", disabled=True)
        generate_code_button = mo.ui.button(value=0, disabled=True)
    
    code_interface
    return code_request_input, generate_code_button


@app.cell
def __(CONFIG, api_key_input, connection_status, code_request_input, generate_code_button, json, mo, requests, user_data):
    # AI Code Generation Logic
    if (connection_status == "connected" and 
        generate_code_button.value > 0 and 
        code_request_input.value):
        
        # Build contextual prompt
        user_context = ""
        if user_data:
            user_context = (
                f"User Profile: {user_data.get('name', 'Developer')} "
                f"({user_data.get('experience', 'Beginner')} level in {user_data.get('language', 'Python')}, "
                f"focusing on {user_data.get('focus', 'general programming')}, "
                f"goals: {user_data.get('goals', 'learning')})"
            )
        
        full_prompt = (
            f"Generate {user_data.get('language', 'Python')} code for: {code_request_input.value}\n\n"
            f"{user_context}\n\n"
            f"Requirements:\n"
            f"- Write clean, well-documented code\n"
            f"- Include proper error handling\n"
            f"- Add docstrings and comments\n"
            f"- Make it appropriate for {user_data.get('experience', 'beginner')} level\n"
            f"- Focus on {user_data.get('focus', 'general programming')} best practices\n\n"
            f"Provide only the code with comments, no additional explanation."
        )
        
        try:
            generation_headers = {
                "x-api-key": api_key_input.value.strip(),
                "Content-Type": "application/json",
                "anthropic-version": CONFIG["api_version"]
            }
            
            generation_payload = {
                "model": CONFIG["model"],
                "max_tokens": CONFIG["max_tokens"],
                "messages": [{"role": "user", "content": full_prompt}]
            }
            
            generation_response = requests.post(
                CONFIG["endpoint"],
                headers=generation_headers,
                json=generation_payload,
                timeout=60
            )
            
            if generation_response.status_code == 200:
                result_data = generation_response.json()
                generated_code = result_data['content'][0]['text']
                
                # Clean up code formatting
                if "```python" in generated_code:
                    generated_code = generated_code.split("```python")[1].split("```")[0].strip()
                elif f"```{user_data.get('language', 'python').lower()}" in generated_code:
                    lang = user_data.get('language', 'python').lower()
                    generated_code = generated_code.split(f"```{lang}")[1].split("```")[0].strip()
                elif "```" in generated_code:
                    generated_code = generated_code.split("```")[1].split("```")[0].strip()
                
                generation_result = mo.vstack([
                    mo.md("### ✅ Code Generated Successfully by Claude AI!"),
                    mo.md(f"```{user_data.get('language', 'python').lower()}\n{generated_code}\n```"),
                    mo.md(
                        "**🎯 This is real AI-generated code!**\n\n" +
                        "**Next Steps:**\n" +
                        "- Copy and test the code in your development environment\n" +
                        "- Modify it to fit your specific needs\n" +
                        "- Ask Claude for explanations or improvements\n" +
                        "- Try more complex requests as you learn!"
                    )
                ])
            else:
                generation_result = mo.md(f"❌ **Generation Failed:** HTTP {generation_response.status_code}")
                
        except Exception as e:
            generation_result = mo.md(f"❌ **Generation Error:** {str(e)}")
    else:
        generation_result = mo.md("*Enter a code request above and click 'Generate Code' to see AI magic!*")
    
    generation_result
    return generation_result,


@app.cell
def __(connection_status, mo):
    # Course Progress and Next Steps
    if connection_status == "connected":
        completion_message = mo.md(
            "## 🎉 Congratulations! Course Complete!\n\n" +
            "### 🏆 What You've Accomplished:\n\n" +
            "✅ **Real API Integration** - Connected to Claude's actual AI API\n" +
            "✅ **Personalized AI** - Customized code generation based on your profile\n" +
            "✅ **Production Skills** - Learned error handling and best practices\n" +
            "✅ **Interactive Development** - Built a reactive AI-powered interface\n\n" +
            "### 🚀 Continue Your AI Journey:\n\n" +
            "**Immediate Next Steps:**\n" +
            "- Experiment with different code requests\n" +
            "- Try various programming languages\n" +
            "- Ask Claude to explain generated code\n" +
            "- Request code reviews and improvements\n\n" +
            "**Advanced Applications:**\n" +
            "- Build a full AI coding assistant\n" +
            "- Integrate Claude into your IDE\n" +
            "- Create domain-specific code generators\n" +
            "- Develop AI-powered learning tools\n\n" +
            "### 📚 Resources for Continued Learning:\n\n" +
            "- [Claude API Documentation](https://docs.anthropic.com/claude/reference)\n" +
            "- [Marimo Documentation](https://docs.marimo.io)\n" +
            "- [AI Programming Best Practices](https://docs.anthropic.com/claude/docs/use-cases)\n" +
            "- [Advanced Prompt Engineering](https://docs.anthropic.com/claude/docs/prompt-engineering)\n\n" +
            "**🌟 You're now equipped to revolutionize your programming workflow with AI!**"
        )
    else:
        completion_message = mo.md(
            "## 🎯 Ready to Start?\n\n" +
            "Complete the API setup above to begin your AI programming journey!\n\n" +
            "**This course will teach you:**\n" +
            "- Real Claude API integration\n" +
            "- Personalized AI code generation\n" +
            "- Production-ready development practices\n" +
            "- Interactive AI-powered programming\n\n" +
            "**Get started by entering your Claude API key above! 🚀**"
        )
    
    completion_message
    return completion_message,


@app.cell
def __(mo):
    # Footer with additional information
    footer = mo.md(
        "---\n\n" +
        "**🛠️ Built with:**\n" +
        "- [Claude AI](https://www.anthropic.com/claude) - Advanced language model\n" +
        "- [Marimo](https://marimo.io) - Reactive Python notebooks\n" +
        "- Real API integration for production-ready AI applications\n\n" +
        "*This notebook demonstrates real AI-powered programming techniques. " +
        "All code generation uses actual Claude API calls, not simulated responses.*"
    )
    footer
    return footer,


if __name__ == "__main__":
    app.run()