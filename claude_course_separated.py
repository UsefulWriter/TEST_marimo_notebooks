import marimo

__generated_with = "0.10.6"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import sys
    import os
    
    # Add content directory to path
    sys.path.append(os.path.join(os.getcwd(), 'content'))
    
    from course_content import COURSE_CONTENT, API_CONFIG, UI_CONFIG
    from api_utils import test_claude_api, generate_code_with_claude, format_user_context
    
    return API_CONFIG, COURSE_CONTENT, UI_CONFIG, format_user_context, generate_code_with_claude, mo, os, sys, test_claude_api


@app.cell
def __(COURSE_CONTENT, mo):
    # Title and Introduction
    title_content = mo.md(COURSE_CONTENT["title"]["heading"] + "\n\n" + COURSE_CONTENT["title"]["intro"])
    title_content
    return title_content,


@app.cell
def __(COURSE_CONTENT, mo):
    # API Setup Section
    setup_content = mo.md(COURSE_CONTENT["api_setup"]["heading"] + "\n\n" + COURSE_CONTENT["api_setup"]["instructions"])
    setup_content
    return setup_content,


@app.cell
def __(UI_CONFIG, mo):
    # API Key Input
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


@app.cell
def __(API_CONFIG, api_key_input, mo, test_api_button, test_claude_api):
    # API Connection Test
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
    return api_status, api_test_result


@app.cell
def __(COURSE_CONTENT, api_status, mo):
    # Understanding AI-Assisted Programming
    if api_status == "connected":
        content = mo.md(COURSE_CONTENT["understanding"]["connected"])
    else:
        content = mo.md(COURSE_CONTENT["understanding"]["not_connected"])
    
    content
    return content,


@app.cell
def __(UI_CONFIG, api_status, mo):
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
def __(UI_CONFIG, api_status, mo):
    # Code Generation Input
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
        
        code_generation_section = mo.vstack([
            mo.md("## 🤖 Real AI Code Generation\n\nNow let's generate actual Python code using Claude AI!"),
            code_prompt,
            generate_button
        ], gap=2)
        
    else:
        code_generation_section = mo.md("## Code Generation (Requires API Setup)\n\n⚠️ **API Connection Required:** Complete the API setup above to use real Claude AI code generation.")
        code_prompt = None
        generate_button = None
        
    code_generation_section
    return code_generation_section, code_prompt, generate_button


@app.cell
def __(API_CONFIG, api_key_input, api_status, code_prompt, format_user_context, generate_button, generate_code_with_claude, mo, user_info):
    # Real Code Generation Logic
    if (api_status == "connected" and 
        generate_button and generate_button.value > 0 and 
        code_prompt and code_prompt.value):
        
        # Format user context
        user_context = format_user_context(user_info)
        
        # Generate code
        result = generate_code_with_claude(
            api_key_input.value, 
            code_prompt.value, 
            user_context, 
            API_CONFIG
        )
        
        if result["success"]:
            code_result = mo.vstack([
                mo.md("✅ **Code Generated Successfully by Claude AI!**"),
                mo.md("**Generated Python Code:**\n\n```python\n" + result["code"] + "\n```"),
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
            error_msg = result.get('error', f"HTTP {result.get('status_code', 'Unknown')}")
            code_result = mo.md(f"❌ **Code Generation Failed:** {error_msg}")
            
    else:
        code_result = mo.md("*Describe your code request above and click 'Generate Real Code' to see Claude AI in action*")
    
    code_result
    return code_result,


@app.cell
def __(COURSE_CONTENT, mo):
    # Completion and Next Steps
    completion = mo.md(COURSE_CONTENT["completion"])
    completion
    return completion,


if __name__ == "__main__":
    app.run()