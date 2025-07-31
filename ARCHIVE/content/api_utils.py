# API Utility Functions
import requests
import json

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

def generate_code_with_claude(api_key, prompt, user_context, config):
    """Generate code using Claude API"""
    full_prompt = f"""Please generate Python code for the following request: {prompt}

{user_context}

Requirements:
- Write clean, well-documented Python code
- Include proper error handling where appropriate  
- Add docstrings explaining what the code does
- Follow Python best practices
- Make the code beginner-friendly with clear variable names

Please provide only the Python code with comments, no additional explanation."""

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

def format_user_context(user_info):
    """Format user information for API context"""
    if not user_info:
        return ""
    
    return f"\nUser context: I'm {user_info.get('name', 'a developer')} with {user_info.get('experience', 'beginner')} experience in {user_info.get('language', 'Python')}, focusing on {user_info.get('focus', 'general programming')}."