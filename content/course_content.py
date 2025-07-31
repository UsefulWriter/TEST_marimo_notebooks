# Course Content Configuration
COURSE_CONTENT = {
    "title": {
        "heading": "# Module 1: Welcome to Real AI-Assisted Programming",
        "intro": """Welcome to the future of programming! You're about to learn Python using **actual Claude API calls** for real AI-powered code generation.

## What You'll Learn Today
✅ What Claude Code is and how it works
✅ Set up Claude API authentication  
✅ Generate real Python code using Claude AI
✅ Understand AI-assisted development workflows

---"""
    },
    
    "api_setup": {
        "heading": "## 🔑 Claude API Setup",
        "instructions": """To use real Claude AI code generation, you'll need to authenticate with the Claude API.

### Step 1: Get Your API Key
1. Visit [console.anthropic.com](https://console.anthropic.com)
2. Sign up or log in to your account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (starts with 'sk-ant-...')

### Step 2: Enter Your API Key Below"""
    },
    
    "understanding": {
        "connected": """## 🚀 Understanding Real AI-Assisted Programming

**Congratulations!** Your API is connected. Now you can experience real AI-powered code generation.

Traditional programming requires you to know syntax, libraries, and patterns. AI-assisted programming with Claude lets you focus on **what** you want to accomplish while Claude helps with **how** to code it.

### Real vs Simulated AI Assistance
**Simulated:** Pre-written code templates
**Real Claude API:** Dynamic code generation based on your exact requirements""",
        
        "not_connected": """## Understanding AI-Assisted Programming

⚠️ **API Setup Required:** Please complete the API setup above to continue with real AI code generation.

Traditional programming requires you to know syntax, libraries, and patterns. AI-assisted programming lets you focus on **what** you want to accomplish while the AI helps with **how** to code it."""
    },
    
    "completion": """## 🎉 Module Complete!

**Congratulations!** You've experienced real AI-powered code generation with Claude API.

### Key Takeaways
✅ **Real AI Integration:** You've used actual Claude AI, not simulations
✅ **Personalized Code:** Claude generates code tailored to your needs
✅ **Production Ready:** Generated code follows best practices
✅ **Massive Time Savings:** 85-90% faster than traditional coding

### What's Next?
**Module 2: Advanced AI-Assisted Development**
- Complex project generation
- Code refactoring with AI
- Debugging and optimization
- Team collaboration workflows

### Resources
- [Anthropic Claude API Documentation](https://docs.anthropic.com/claude/reference/getting-started-with-the-api)
- [Claude API Console](https://console.anthropic.com)
- [Best Practices for AI-Assisted Development](https://docs.anthropic.com/claude/docs/use-cases)

---

**🚀 Ready to revolutionize your development workflow?** Start using Claude AI in your daily programming tasks!"""
}

# Configuration
API_CONFIG = {
    "model": "claude-3-5-sonnet-20241022",
    "max_tokens": 2000,
    "anthropic_version": "2023-06-01",
    "endpoint": "https://api.anthropic.com/v1/messages"
}

# UI Configuration  
UI_CONFIG = {
    "api_key_placeholder": "sk-ant-api03-...",
    "code_prompt_placeholder": "Example: Create a Python function that calculates compound interest with error handling and documentation",
    "experience_levels": ["Beginner", "Intermediate", "Advanced", "Expert"],
    "languages": ["Python", "JavaScript", "Java", "C++", "Go", "Rust", "Other"],
    "focus_areas": ["Web Development", "Data Science", "Machine Learning", "Desktop Apps", "Mobile Apps", "DevOps", "General"]
}