import marimo

__generated_with = "0.10.6"
app = marimo.App(width="medium")


# =============================================================================
# CONTENT CONFIGURATION CELLS
# =============================================================================

@app.cell
def __():
    import marimo as mo
    COURSE_CONTENT = {
        "title": {
            "heading": "# Module 1: Welcome to Real AI-Assisted Programming",
            "intro": ("Welcome to the future of programming! You're about to learn Python using **actual Claude API calls** for real AI-powered code generation.\n\n" +
                     "## What You'll Learn Today\n" +
                     "✅ What Claude Code is and how it works\n" +
                     "✅ Set up Claude API authentication\n" +
                     "✅ Generate real Python code using Claude AI\n" +
                     "✅ Understand AI-assisted development workflows\n\n" +
                     "---")
        },
        
        "api_setup": ("## 🔑 Claude API Setup\n\n" +
                     "To use real Claude AI code generation, you'll need to authenticate with the Claude API.\n\n" +
                     "### Step 1: Get Your API Key\n" +
                     "1. Visit [console.anthropic.com](https://console.anthropic.com)\n" +
                     "2. Sign up or log in to your account\n" +
                     "3. Navigate to API Keys section\n" +
                     "4. Create a new API key\n" +
                     "5. Copy the key (starts with 'sk-ant-...')\n\n" +
                     "### Step 2: Enter Your API Key Below"),
        
        "understanding": {
            "connected": ("## 🚀 Understanding Real AI-Assisted Programming\n\n" +
                         "**Congratulations!** Your API is connected. Now you can experience real AI-powered code generation.\n\n" +
                         "Traditional programming requires you to know syntax, libraries, and patterns. AI-assisted programming with Claude lets you focus on **what** you want to accomplish while Claude helps with **how** to code it.\n\n" +
                         "### Real vs Simulated AI Assistance\n" +
                         "**Simulated:** Pre-written code templates\n" +
                         "**Real Claude API:** Dynamic code generation based on your exact requirements"),
            
            "not_connected": ("## Understanding AI-Assisted Programming\n\n" +
                             "⚠️ **API Setup Required:** Please complete the API setup above to continue with real AI code generation.\n\n" +
                             "Traditional programming requires you to know syntax, libraries, and patterns. AI-assisted programming lets you focus on **what** you want to accomplish while the AI helps with **how** to code it.")
        }
    }
    return COURSE_CONTENT, mo


@app.cell
def __():
    # API Configuration
    API_CONFIG = {
        "model": "claude-3-5-sonnet-20241022",
        "max_tokens": 2000,
        "anthropic_version": "2023-06-01",
        "endpoint": "https://api.anthropic.com/v1/messages"
    }
    
    return API_CONFIG,


@app.cell
def __():
    # UI Configuration
    UI_CONFIG = {
        "api_key_placeholder": "sk-ant-api03-...",
        "code_prompt_placeholder": "Example: Create a Python function that calculates compound interest with error handling and documentation",
        "experience_levels": ["Beginner", "Intermediate", "Advanced", "Expert"],
        "languages": ["Python", "JavaScript", "Java", "C++", "Go", "Rust", "Other"],
        "focus_areas": ["Web Development", "Data Science", "Machine Learning", "Desktop Apps", "Mobile Apps", "DevOps", "General"]
    }
    
    return UI_CONFIG,


# =============================================================================
# UTILITY FUNCTION CELLS
# =============================================================================

@app.cell
def __():
    import requests
    return requests,


@app.cell
def __(requests):
    # API Testing Utility
    def test_claude_api(api_key, config):
        """Test Claude API connection"""
        headers = {
            "x-api-key": api_key.strip(),
            "Content-Type": "application/json",
            "anthropic-version": config["anthropic_version"]
        }
        
        payload = {
            "model": config["model"],
            "max_tokens": 50,
            "messages": [{"role": "user", "content": "Say 'API connected!'"}]
        }
        
        try:
            response = requests.post(config["endpoint"], headers=headers, json=payload, timeout=30)
            return {
                "success": response.status_code == 200,
                "status_code": response.status_code,
                "response": response
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    return test_claude_api,


@app.cell
def __(requests):
    # Code Generation Utility
    def generate_code_with_claude(api_key, prompt, user_context, config):
        """Generate code using Claude API"""
        full_prompt = (f"Please generate Python code for the following request: {prompt}\n\n" +
                      f"{user_context}\n\n" +
                      "Requirements:\n" +
                      "- Write clean, well-documented Python code\n" +
                      "- Include proper error handling where appropriate\n" +
                      "- Add docstrings explaining what the code does\n" +
                      "- Follow Python best practices\n" +
                      "- Make the code beginner-friendly with clear variable names\n\n" +
                      "Please provide only the Python code with comments, no additional explanation.")

        headers = {
            "x-api-key": api_key.strip(),
            "Content-Type": "application/json",
            "anthropic-version": config["anthropic_version"]
        }
        
        payload = {
            "model": config["model"],
            "max_tokens": config["max_tokens"],
            "messages": [{"role": "user", "content": full_prompt}]
        }
        
        try:
            response = requests.post(config["endpoint"], headers=headers, json=payload, timeout=60)
            
            if response.status_code == 200:
                result = response.json()
                generated_code = result['content'][0]['text']
                
                # Clean up code formatting
                if "```python" in generated_code:
                    generated_code = generated_code.split("```python")[1].split("```")[0].strip()
                elif "```" in generated_code:
                    generated_code = generated_code.split("```")[1].split("```")[0].strip()
                    
                return {"success": True, "code": generated_code}
            else:
                return {"success": False, "status_code": response.status_code, "response": response}
                
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    return generate_code_with_claude,


@app.cell
def __():
    # User Context Utility
    def format_user_context(user_info):
        """Format user information for API context"""
        if not user_info:
            return ""
        
        return f"\nUser context: I'm {user_info.get('name', 'a developer')} with {user_info.get('experience', 'beginner')} experience in {user_info.get('language', 'Python')}, focusing on {user_info.get('focus', 'general programming')}."
    
    return format_user_context,


# =============================================================================
# PRESENTATION CELLS
# =============================================================================

@app.cell
def __(COURSE_CONTENT, mo):
    # Title and Introduction
    title_section = mo.md(COURSE_CONTENT["title"]["heading"] + "\n\n" + COURSE_CONTENT["title"]["intro"])
    title_section
    return title_section,


@app.cell
def __(COURSE_CONTENT, mo):
    # API Setup Instructions
    setup_section = mo.md(COURSE_CONTENT["api_setup"])
    setup_section
    return setup_section,


@app.cell
def __(UI_CONFIG, mo):
    # API Key Input Form
    api_key_input = mo.ui.text(
        placeholder=UI_CONFIG["api_key_placeholder"],
        label="Enter your Claude API key:",
        kind="password"
    )
    
    test_api_button = mo.ui.button(
        value=0,
        on_click=lambda v: v + 1,
        label="🔍 Test API Connection",
        kind="success"
    )
    
    api_form = mo.vstack([
        mo.md("**Your Claude API Key:**"),
        api_key_input,
        test_api_button
    ], gap=2)
    
    api_form
    return api_form, api_key_input, test_api_button


# =============================================================================
# BUSINESS LOGIC CELLS
# =============================================================================

@app.cell
def __(API_CONFIG, api_key_input, mo, test_api_button, test_claude_api):
    # API Connection Testing Logic
    if test_api_button.value > 0 and api_key_input.value:
        result = test_claude_api(api_key_input.value, API_CONFIG)
        
        if result["success"]:
            api_test_result = mo.md("✅ **API Connection Successful!** You can now generate real code with Claude AI.")
            api_status = "connected"
        else:
            error_msg = f"Status: {result.get('status_code', 'Unknown')}"
            if result.get('status_code') == 404:
                error_msg += " - API endpoint not found. Check your API key format."
            elif result.get('status_code') == 401:
                error_msg += " - Invalid API key. Please check your key."
            elif result.get('status_code') == 403:
                error_msg += " - API key doesn't have permission."
            elif 'error' in result:
                error_msg = f"Error: {result['error']}"
                
            api_test_result = mo.md(f"❌ **API Connection Failed:** {error_msg}")
            api_status = "failed"
    elif test_api_button.value > 0:
        api_test_result = mo.md("⚠️ **Please enter your API key first**")
        api_status = "no_key"
    else:
        api_test_result = mo.md("*Enter your API key above and click 'Test API Connection' to verify it works*")
        api_status = "not_tested"
    
    api_test_result
    return api_test_result, api_status


@app.cell
def __(COURSE_CONTENT, api_status, mo):
    # Dynamic Content Based on API Status
    if api_status == "connected":
        understanding_section = mo.md(COURSE_CONTENT["understanding"]["connected"])
    else:
        understanding_section = mo.md(COURSE_CONTENT["understanding"]["not_connected"])
    
    understanding_section
    return understanding_section,


@app.cell
def __(UI_CONFIG, api_status, mo):
    # User Information Collection
    if api_status == "connected":
        personal_info_form = (
            mo.md(
                "## 👤 Tell Claude About Yourself\n\n" +
                "Help Claude generate more personalized code:\n\n" +
                "Your name: {name}\n\n" +
                "Experience level: {experience}\n\n" +
                "Favorite programming language: {language}\n\n" +
                "Current project focus: {focus}"
            )
            .batch(
                name=mo.ui.text(placeholder="Your name", label="Name"),
                experience=mo.ui.dropdown(
                    options=UI_CONFIG["experience_levels"],
                    value="Beginner",
                    label="Programming Experience"
                ),
                language=mo.ui.dropdown(
                    options=UI_CONFIG["languages"],
                    value="Python",
                    label="Favorite Language"
                ),
                focus=mo.ui.dropdown(
                    options=UI_CONFIG["focus_areas"],
                    value="General",
                    label="Project Focus"
                )
            )
        )
        personal_info_form
    else:
        personal_info_form = mo.md("*Complete API setup above to continue*")
        personal_info_form
    return personal_info_form,


@app.cell
def __(api_status, mo, personal_info_form):
    # User Profile Display
    if api_status == "connected" and hasattr(personal_info_form, 'value') and personal_info_form.value:
        user_info = personal_info_form.value
        profile_display = mo.md(
            f"**Profile Created:** Welcome, {user_info.get('name', 'Developer')}!\n\n" +
            f"**Experience:** {user_info.get('experience', 'Beginner')}\n" +
            f"**Language:** {user_info.get('language', 'Python')}\n" +
            f"**Focus:** {user_info.get('focus', 'General')}\n\n" +
            "Claude will use this information to generate more relevant code examples."
        )
    else:
        profile_display = mo.md("*Fill out your profile above to see your information*")
        user_info = {}
    
    profile_display
    return profile_display, user_info


@app.cell  
def __(UI_CONFIG, api_status, mo):
    # Code Generation Interface
    if api_status == "connected":
        code_prompt = mo.ui.text_area(
            placeholder=UI_CONFIG["code_prompt_placeholder"],
            label="Describe the code you want Claude to generate:",
            full_width=True,
            rows=4
        )
        
        generate_button = mo.ui.button(
            value=0,
            on_click=lambda v: v + 1,
            label="🚀 Generate Real Code with Claude AI",
            kind="success"
        )
        
        code_interface = mo.vstack([
            mo.md("## 🤖 Real AI Code Generation\n\nDescribe what you want to build:"),
            code_prompt,
            generate_button
        ], gap=2)
    else:
        code_interface = mo.md("## Code Generation (Requires API Setup)\n\n⚠️ **API Connection Required**")
        code_prompt = mo.ui.text_area(value="", disabled=True)
        generate_button = mo.ui.button(value=0, disabled=True)
        
    code_interface
    return code_interface, code_prompt, generate_button


@app.cell
def __(API_CONFIG, api_key_input, api_status, code_prompt, format_user_context, generate_button, generate_code_with_claude, mo, user_info):
    # Code Generation Logic
    try:
        if (api_status == "connected" and 
            generate_button and hasattr(generate_button, 'value') and generate_button.value > 0 and 
            code_prompt and hasattr(code_prompt, 'value') and code_prompt.value):
            
            user_context = format_user_context(user_info if 'user_info' in locals() else {})
            result = generate_code_with_claude(api_key_input.value, code_prompt.value, user_context, API_CONFIG)
            
            if result["success"]:
                code_result = mo.vstack([
                    mo.md("✅ **Code Generated Successfully by Claude AI!**"),
                    mo.md("```python\n" + result["code"] + "\n```"),
                    mo.md("🎯 **This is real AI-generated code!** Try running it in Python.")
                ])
            else:
                error_msg = result.get('error', f"HTTP {result.get('status_code', 'Unknown')}")
                code_result = mo.md(f"❌ **Code Generation Failed:** {error_msg}")
        else:
            code_result = mo.md("*Enter a code request above and click Generate*")
    except NameError:
        code_result = mo.md("*Loading... Please ensure all previous cells have run*")
    
    code_result
    return code_result,


@app.cell
def __(mo):
    # Course Completion
    completion = mo.md("## 🎉 Module Complete!\n\n" +
                      "**Congratulations!** You've experienced real AI-powered code generation.\n\n" +
                      "### Key Takeaways\n" +
                      "✅ **Real AI Integration** - Actual Claude API calls\n" +
                      "✅ **Personalized Code** - Tailored to your experience\n" +
                      "✅ **Production Ready** - Follows best practices\n" +
                      "✅ **Massive Time Savings** - 85-90% faster development\n\n" +
                      "**🚀 Ready to revolutionize your workflow?** Start using Claude AI in your daily programming!")
    
    completion
    return completion,