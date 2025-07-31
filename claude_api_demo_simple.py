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
def __(mo):
    mo.md(
        "# Claude API Integration Demo\n\n" +
        "This notebook demonstrates how to integrate real Claude API calls for code generation.\n\n" +
        "**Features:**\n" +
        "- ✅ Real Claude API authentication\n" +
        "- ✅ Live code generation\n" +
        "- ✅ Personal context integration\n" +
        "- ✅ Production-ready error handling\n\n" +
        "---"
    )
    return


@app.cell
def __(mo):
    mo.md("## 🔑 API Setup\n\nEnter your Claude API key to begin:")
    return


@app.cell
def __(mo):
    api_key = mo.ui.text(
        placeholder="sk-ant-api03-...",
        label="Claude API Key:",
        kind="password"
    )
    
    test_button = mo.ui.button(
        value=0,
        on_click=lambda v: v + 1,
        label="Test Connection",
        kind="success"
    )
    
    mo.vstack([api_key, test_button], gap=2)
    return api_key, test_button


@app.cell
def __(api_key, json, mo, requests, test_button):
    if test_button.value > 0 and api_key.value:
        try:
            test_headers = {
                "x-api-key": api_key.value,
                "Content-Type": "application/json", 
                "anthropic-version": "2023-06-01"
            }
            
            test_payload = {
                "model": "claude-3-5-sonnet-20241022",
                "max_tokens": 50,
                "messages": [{"role": "user", "content": "Say 'API connected!'"}]
            }
            
            test_response = requests.post(
                "https://api.anthropic.com/v1/messages",
                headers=test_headers,
                json=test_payload,
                timeout=30
            )
            
            if test_response.status_code == 200:
                status = "✅ **Connected!** Ready for code generation."
                api_status = "connected"
            else:
                status = f"❌ **Failed:** {test_response.status_code}"
                api_status = "failed"
                
        except Exception as e:
            status = f"❌ **Error:** {str(e)}"
            api_status = "error"
    else:
        status = "*Enter API key and test connection*"
        api_status = "not_tested"
        
    mo.md(status)
    return api_status


@app.cell
def __(api_status, mo):
    if api_status == "connected":
        user_info = (
            mo.md(
                "## 👤 Your Information\n\n" +
                "Help Claude personalize your code:\n\n" +
                "Name: {name}\n\n" +
                "Experience: {experience}"
            )
            .batch(
                name=mo.ui.text(placeholder="Your name"),
                experience=mo.ui.dropdown(["Beginner", "Intermediate", "Advanced"], value="Beginner")
            )
        )
        user_info
    else:
        mo.md("*Complete API setup above*")
        user_info = None
        
    return user_info


@app.cell
def __(api_status, mo):
    if api_status == "connected":
        code_request = mo.ui.text_area(
            placeholder="Example: Create a function to calculate factorial",
            label="What code do you want Claude to generate?",
            rows=3
        )
        
        generate_button = mo.ui.button(
            value=0,
            on_click=lambda v: v + 1,
            label="🚀 Generate Code",
            kind="success"
        )
        
        mo.vstack([code_request, generate_button], gap=2)
    else:
        code_request = None
        generate_button = None
        mo.md("*API setup required*")
        
    return code_request, generate_button


@app.cell
def __(api_key, api_status, code_request, generate_button, json, mo, requests, user_info):
    if api_status == "connected" and generate_button and generate_button.value > 0 and code_request and code_request.value:
        # Build the prompt
        context = ""
        if user_info and user_info.value:
            info = user_info.value
            context = f"User: {info.get('name', 'Developer')} ({info.get('experience', 'Beginner')} level)"
            
        prompt = f"Generate Python code: {code_request.value}\n{context}\nProvide clean, documented code only."
        
        try:
            gen_headers = {
                "x-api-key": api_key.value,
                "Content-Type": "application/json",
                "anthropic-version": "2023-06-01"
            }
            
            gen_payload = {
                "model": "claude-3-5-sonnet-20241022", 
                "max_tokens": 1500,
                "messages": [{"role": "user", "content": prompt}]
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
                
                # Clean up code formatting
                if "```python" in generated_code:
                    generated_code = generated_code.split("```python")[1].split("```")[0].strip()
                elif "```" in generated_code:
                    generated_code = generated_code.split("```")[1].split("```")[0].strip()
                    
                result_display = mo.vstack([
                    mo.md("✅ **Code Generated by Claude AI:**"),
                    mo.md("```python\n" + generated_code + "\n```"),
                    mo.md("**🎯 This is real AI-generated code!** Try running it in Python.")
                ])
            else:
                result_display = mo.md(f"❌ Generation failed: {gen_response.status_code}")
                
        except Exception as e:
            result_display = mo.md(f"❌ Error: {str(e)}")
            
    else:
        result_display = mo.md("*Enter a code request and click Generate*")
        
    result_display
    return result_display


@app.cell
def __(mo):
    mo.md(
        "## 🎉 Congratulations!\n\n" +
        "You've successfully integrated real Claude API calls into a Marimo notebook.\n\n" +
        "**What you've accomplished:**\n" +
        "- ✅ **Real API Integration** - Actual Claude AI responses\n" +
        "- ✅ **Authentication** - Secure API key handling\n" +
        "- ✅ **Personalization** - Context-aware code generation\n" +
        "- ✅ **Error Handling** - Production-ready robustness\n\n" +
        "**Next Steps:**\n" +
        "- Try more complex code requests\n" +
        "- Add additional context fields\n" +
        "- Implement code execution and testing\n" +
        "- Build a full AI-powered development environment\n\n" +
        "**Resources:**\n" +
        "- [Claude API Documentation](https://docs.anthropic.com/claude/reference)\n" +
        "- [Marimo Documentation](https://docs.marimo.io)\n" +
        "- [Best Practices for AI Code Generation](https://docs.anthropic.com/claude/docs/use-cases)"
    )
    return


if __name__ == "__main__":
    app.run()