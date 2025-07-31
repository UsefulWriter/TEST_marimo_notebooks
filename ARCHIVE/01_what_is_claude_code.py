import marimo

__generated_with = "0.10.6"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import plotly.express as px
    import plotly.graph_objects as go
    from datetime import datetime
    import random
    return datetime, go, mo, np, pd, plt, px, random


@app.cell
def __(mo):
    # Title and Introduction
    mo.md(
        """
        # Module 1: What is Claude Code?
        ## Understanding the AI-Assisted Development Revolution
        
        Welcome to your journey into the future of software development! Claude Code represents a fundamental paradigm shift from traditional coding tools to **autonomous AI development partners**.
        
        Released by Anthropic in February 2025, Claude Code transforms how we think about programming - moving beyond simple autocomplete to intelligent, context-aware development assistance that understands entire codebases and executes complex multi-step tasks through natural language.
        
        ---
        """
    )
    return


@app.cell
def __(mo):
    # Learning objectives
    mo.md(
        """
        ## 🎯 Learning Objectives
        
        By the end of this module, you will:
        
        - ✅ Understand the fundamental paradigm shift from traditional coding to AI-assisted development
        - ✅ Recognize Claude Code's unique capabilities and how they differ from other AI tools
        - ✅ Identify when and why to use Claude Code for different development scenarios
        - ✅ Appreciate the revolutionary impact on developer productivity and workflow
        
        **Estimated Time:** 15-20 minutes
        """
    )
    return


@app.cell
def __(mo):
    # Interactive paradigm comparison
    comparison_selector = mo.ui.dropdown(
        options={
            "traditional": "🔧 Traditional Development",
            "autocomplete": "💡 Code Completion Tools (Copilot)",
            "claude_code": "🤖 Claude Code (AI Agent)"
        },
        value="traditional",
        label="Select Development Approach to Explore"
    )
    
    mo.vstack([
        mo.md("## 🔄 Interactive: Development Paradigm Comparison"),
        mo.md("Explore how different development approaches handle the same task:"),
        comparison_selector
    ])
    return comparison_selector


@app.cell
def __(comparison_selector, mo):
    # Dynamic content based on selection
    if comparison_selector.value == "traditional":
        content = mo.md("""
        ### 🔧 Traditional Development Approach
        
        **Task:** Add user authentication to a Flask web application
        
        **Developer Process:**
        1. 🔍 Research authentication libraries and best practices
        2. 📚 Read documentation for Flask-Login, bcrypt, session management
        3. ⌨️ Write authentication models, routes, and templates manually
        4. 🧪 Create unit tests for each component
        5. 🐛 Debug integration issues and edge cases
        6. 📝 Update documentation and comments
        
        **Time Required:** 6-12 hours for experienced developer  
        **Files Modified:** 8-15 files manually  
        **Cognitive Load:** High - must remember syntax, patterns, edge cases  
        **Error Rate:** Moderate - manual typing introduces bugs  
        """)
        
    elif comparison_selector.value == "autocomplete":
        content = mo.md("""
        ### 💡 Code Completion Tools (GitHub Copilot)
        
        **Task:** Add user authentication to a Flask web application
        
        **Developer Process:**
        1. 🔍 Research overall architecture (still manual)
        2. ⌨️ Start typing - get intelligent autocomplete suggestions
        3. ✏️ Accept/modify suggestions line by line
        4. 🔄 Manually coordinate changes across multiple files
        5. 🧪 Write tests with AI assistance for individual functions
        6. 🐛 Debug integration issues manually
        
        **Time Required:** 4-8 hours (30-40% faster)  
        **Files Modified:** 8-15 files with AI-assisted typing  
        **Cognitive Load:** Medium - AI helps with syntax, but architecture is manual  
        **Error Rate:** Lower - fewer typos, but integration errors remain  
        """)
        
    else:  # claude_code
        content = mo.md("""
        ### 🤖 Claude Code (AI Development Agent)
        
        **Task:** Add user authentication to a Flask web application
        
        **Developer Process:**
        1. 💬 Natural language: *"Add secure user authentication to this Flask app with login, registration, password reset, and session management"*
        2. 🤖 Claude analyzes entire codebase structure and dependencies
        3. ⚡ Claude creates models, routes, templates, tests, and documentation
        4. 🔄 Claude coordinates changes across all necessary files
        5. ✅ Claude runs tests and fixes integration issues automatically
        6. 📊 Review and approve changes
        
        **Time Required:** 1-2 hours (80-90% faster)  
        **Files Modified:** 8-15 files coordinated automatically  
        **Cognitive Load:** Low - focus on requirements, not implementation  
        **Error Rate:** Very Low - AI handles integration and edge cases  
        """)
    
    content
    return content


@app.cell
def __(mo):
    # Key capabilities section
    mo.md("""
    ## 🚀 Claude Code's Revolutionary Capabilities
    
    Claude Code isn't just another coding assistant - it's an **autonomous development agent** that fundamentally changes how software is built.
    """)
    return


@app.cell
def __(mo):
    # Interactive capability explorer
    capability_selector = mo.ui.dropdown(
        options={
            "context": "🧠 Deep Codebase Understanding",
            "agentic": "🤖 Agentic Terminal Operation", 
            "multifile": "📁 Multi-File Coordination",
            "git": "🔄 Git Workflow Automation",
            "thinking": "💭 Extended Thinking Modes"
        },
        value="context",
        label="Explore Claude Code's Core Capabilities"
    )
    
    mo.vstack([
        capability_selector,
        mo.md("---")
    ])
    return capability_selector


@app.cell
def __(capability_selector, mo):
    # Dynamic capability explanations
    if capability_selector.value == "context":
        capability_content = mo.md("""
        ### 🧠 Deep Codebase Understanding
        
        **200K Token Context Window** (~150,000 words)
        - Analyzes entire project structure in a single pass
        - Understands relationships between files, functions, and modules  
        - Maintains context across long development sessions
        - No need to manually select or explain code snippets
        
        **Example:** Claude can understand how a change to your database model will affect API endpoints, frontend components, and test files - all automatically.
        
        **Traditional Tools:** Limited context, require manual code selection  
        **Claude Code:** Sees the full picture from day one  
        """)
        
    elif capability_selector.value == "agentic":
        capability_content = mo.md("""
        ### 🤖 Agentic Terminal Operation
        
        **Lives in Your Terminal**
        - Direct command-line integration with your development environment
        - Autonomous task execution without constant supervision
        - Searches, analyzes, and maps project dependencies automatically
        - Makes intelligent decisions about implementation approaches
        
        **Example:** Ask Claude to "optimize database queries" and it will:
        1. Analyze your current queries and identify bottlenecks
        2. Research your specific database engine's optimization features
        3. Implement improvements across multiple files
        4. Update related documentation and tests
        
        **Traditional Tools:** You drive every decision  
        **Claude Code:** Autonomous agent that thinks and acts  
        """)
        
    elif capability_selector.value == "multifile":
        capability_content = mo.md("""
        ### 📁 Multi-File Coordination
        
        **Coordinated Changes Across Related Files**
        - Automatically identifies which files need updates
        - Maintains consistency across models, views, tests, and documentation
        - Handles complex refactoring that touches dozens of files
        - Prevents breaking changes through intelligent dependency analysis
        
        **Example:** Renaming a database field triggers updates to:
        - Database migration files
        - API serializers and validators  
        - Frontend components and forms
        - Unit and integration tests
        - API documentation
        
        **Traditional Tools:** Manual file-by-file editing with high error risk  
        **Claude Code:** Orchestrates changes like a senior architect  
        """)
        
    elif capability_selector.value == "git":
        capability_content = mo.md("""
        ### 🔄 Git Workflow Automation
        
        **Professional Version Control Integration**
        - Generates meaningful commit messages following conventions
        - Creates comprehensive pull request descriptions
        - Resolves merge conflicts intelligently  
        - Manages branching and release workflows
        
        **Example:** Claude can:
        - Analyze your staged changes and create a perfect commit message
        - Generate PR descriptions with testing instructions
        - Resolve complex merge conflicts while preserving both sides' intent
        - Create hotfix branches and manage release procedures
        
        **Traditional Tools:** Manual git commands and messages  
        **Claude Code:** Professional-grade version control automation  
        """)
        
    else:  # thinking
        capability_content = mo.md("""
        ### 💭 Extended Thinking Modes
        
        **Four Levels of AI Reasoning**
        - **think:** Quick analysis for straightforward problems
        - **think hard:** Deep analysis for complex architectural decisions  
        - **think harder:** Extended reasoning for optimization challenges
        - **ultrathink:** Maximum reasoning for critical system design
        
        **Example:** Use "ultrathink about scalability" for:
        - Database sharding strategies
        - Microservice architecture design
        - Performance optimization approaches
        - Security vulnerability assessment
        
        **Traditional Tools:** Your brain does all the thinking  
        **Claude Code:** AI reasoning augments your decision-making  
        """)
    
    capability_content
    return capability_content


@app.cell
def __(mo):
    # Model comparison section
    mo.md("""
    ## 🏆 Claude 4 Models: Your Development Partners
    
    Claude Code offers two world-class AI models, both achieving >72% on SWE-bench (industry standard for AI coding ability):
    """)
    return


@app.cell
def __(mo, pd):
    # Model comparison table
    model_data = {
        "Feature": [
            "SWE-bench Score",
            "Best For", 
            "Speed",
            "Context Window",
            "Cost Level",
            "Thinking Modes"
        ],
        "Claude Sonnet 4": [
            "72.7%",
            "Daily development tasks",
            "Fast",
            "200K tokens",
            "Standard",
            "All modes available"
        ],
        "Claude Opus 4": [
            "72.5%", 
            "Complex architectural work",
            "Thoughtful",
            "200K tokens", 
            "Premium",
            "Extended reasoning"
        ]
    }
    
    model_df = pd.DataFrame(model_data)
    
    mo.vstack([
        mo.md("### Model Comparison"),
        mo.as_html(model_df.to_html(index=False, classes="table table-striped")),
        mo.md("""
        **Recommendation:** Start with **Sonnet 4** for everyday coding. Upgrade to **Opus 4** when you need:
        - Complex system architecture decisions
        - Advanced debugging of intricate issues  
        - Large-scale refactoring projects
        - Performance optimization analysis
        """)
    ])
    return model_data, model_df


@app.cell
def __(mo):
    # Interactive productivity calculator
    mo.md("""
    ## 📈 Interactive: Productivity Impact Calculator
    
    See how Claude Code could transform your development workflow:
    """)
    return


@app.cell
def __(mo):
    # Productivity calculator widgets
    current_hours = mo.ui.slider(
        start=10,
        stop=60, 
        value=40,
        label="Current coding hours per week",
        show_value=True
    )
    
    bug_time = mo.ui.slider(
        start=1,
        stop=8,
        value=3,
        label="Average hours per bug fix",
        show_value=True
    )
    
    project_size = mo.ui.dropdown(
        options={
            "small": "Small (< 1K lines)",
            "medium": "Medium (1K-10K lines)", 
            "large": "Large (10K+ lines)"
        },
        value="medium",
        label="Typical project size"
    )
    
    mo.vstack([
        mo.md("### Your Current Development Profile"),
        current_hours,
        bug_time,
        project_size
    ])
    return bug_time, current_hours, project_size


@app.cell
def __(bug_time, current_hours, mo, project_size):
    # Calculate productivity improvements
    hours_per_week = current_hours.value
    bug_hours = bug_time.value
    
    # Improvement factors based on real case studies
    if project_size.value == "small":
        speed_multiplier = 2.0  
        bug_reduction = 0.5
        story_points_increase = 1.8
    elif project_size.value == "medium":
        speed_multiplier = 2.6  # Based on case study: 164% increase
        bug_reduction = 0.4     # 60% reduction in bug time
        story_points_increase = 2.6
    else:  # large
        speed_multiplier = 3.0
        bug_reduction = 0.3  
        story_points_increase = 3.0
    
    # Calculate improvements
    new_coding_hours = hours_per_week / speed_multiplier
    time_saved = hours_per_week - new_coding_hours
    new_bug_time = bug_hours * bug_reduction
    bug_time_saved = bug_hours - new_bug_time
    
    # Create visualization
    improvement_data = {
        "Metric": ["Weekly Coding Hours", "Bug Fix Time", "Story Points/Week"],
        "Before Claude Code": [hours_per_week, bug_hours, 14],
        "With Claude Code": [new_coding_hours, new_bug_time, 14 * story_points_increase],
        "Improvement": [f"{time_saved:.1f} hours saved", f"{bug_time_saved:.1f} hours saved", f"+{((story_points_increase-1)*100):.0f}%"]
    }
    
    results_html = f"""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                color: white; padding: 25px; border-radius: 15px; margin: 20px 0;">
        <h3 style="margin-top: 0; color: #fff;">🚀 Your Productivity Transformation</h3>
        
        <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px; margin: 20px 0;">
            <div style="background: rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; text-align: center;">
                <h4 style="margin: 0; color: #ffd700;">Weekly Time Savings</h4>
                <div style="font-size: 2em; font-weight: bold; margin: 10px 0;">{time_saved:.1f}</div>
                <div>hours per week</div>
            </div>
            
            <div style="background: rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; text-align: center;">
                <h4 style="margin: 0; color: #ffd700;">Bug Resolution</h4>
                <div style="font-size: 2em; font-weight: bold; margin: 10px 0;">{new_bug_time:.1f}</div>
                <div>hours per bug</div>
            </div>
            
            <div style="background: rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; text-align: center;">
                <h4 style="margin: 0; color: #ffd700;">Productivity Boost</h4>
                <div style="font-size: 2em; font-weight: bold; margin: 10px 0;">{((speed_multiplier-1)*100):.0f}%</div>
                <div>faster development</div>
            </div>
        </div>
        
        <div style="background: rgba(255,255,255,0.1); padding: 15px; border-radius: 10px; margin-top: 15px;">
            <strong>💡 What this means:</strong> You could complete your current workload in {new_coding_hours:.1f} hours 
            instead of {hours_per_week:.0f} hours, giving you {time_saved:.1f} extra hours per week for:
            <ul style="margin: 10px 0;">
                <li>Learning new technologies and skills</li>
                <li>Taking on more challenging projects</li>
                <li>Improving work-life balance</li>
                <li>Strategic thinking and architecture design</li>
            </ul>
        </div>
    </div>
    """
    
    mo.Html(results_html)
    return (
        bug_reduction,
        bug_time_saved,
        hours_per_week,
        improvement_data,
        new_bug_time,
        new_coding_hours,
        results_html,
        speed_multiplier,
        story_points_increase,
        time_saved,
    )


@app.cell
def __(mo):
    # When to use Claude Code section
    mo.md("""
    ## 🎯 When to Use Claude Code vs. Other Tools
    
    Understanding when Claude Code provides the most value is crucial for maximizing your productivity:
    """)
    return


@app.cell
def __(mo):
    # Decision tree selector
    scenario_selector = mo.ui.dropdown(
        options={
            "new_feature": "🆕 Building a new feature from scratch",
            "debugging": "🐛 Debugging complex issues", 
            "refactoring": "🔧 Large-scale refactoring",
            "learning": "📚 Learning new frameworks/languages",
            "simple_fix": "⚡ Simple bug fixes",
            "exploration": "🔍 Code exploration and understanding"
        },
        value="new_feature",
        label="Select your development scenario"
    )
    
    mo.vstack([
        mo.md("### Decision Helper: Choose the Right Tool"),
        scenario_selector
    ])
    return scenario_selector


@app.cell
def __(mo, scenario_selector):
    # Dynamic recommendations based on scenario
    if scenario_selector.value == "new_feature":
        recommendation = mo.md("""
        ### 🆕 Building a New Feature from Scratch
        
        **🏆 BEST CHOICE: Claude Code**
        
        **Why Claude Code Excels:**
        - Understands your entire codebase architecture
        - Creates coordinated changes across multiple files
        - Generates comprehensive tests and documentation
        - Follows your existing code patterns and conventions
        
        **Example Command:**
        ```
        > Add user profile management with photo upload, privacy settings, 
          and activity history. Include REST API, React components, and tests.
        ```
        
        **Expected Outcome:** Complete feature implementation in 1-2 hours vs. 1-2 days manually
        """)
        
    elif scenario_selector.value == "debugging":
        recommendation = mo.md("""
        ### 🐛 Debugging Complex Issues
        
        **🏆 BEST CHOICE: Claude Code**
        
        **Why Claude Code Excels:**
        - Analyzes error patterns across your entire codebase
        - Understands complex interactions between components
        - Suggests root cause fixes, not just symptom patches
        - Extended thinking modes for difficult problems
        
        **Example Command:**
        ```
        > Debug this memory leak in the user session management. 
          The app crashes after 1000+ concurrent users.
        ```
        
        **Expected Outcome:** Root cause identification and fix in 30 minutes vs. hours of manual debugging
        """)
        
    elif scenario_selector.value == "refactoring":
        recommendation = mo.md("""
        ### 🔧 Large-Scale Refactoring
        
        **🏆 BEST CHOICE: Claude Code**
        
        **Why Claude Code Excels:**
        - Coordinates changes across dozens of files safely
        - Maintains API compatibility while improving internals
        - Updates all dependent code automatically
        - Comprehensive test updates to match changes
        
        **Example Command:**
        ```
        > Refactor the authentication system to use JWT tokens instead 
          of sessions. Maintain backward compatibility.
        ```
        
        **Expected Outcome:** Complete refactoring in 2-3 hours vs. 2-3 days with high error risk
        """)
        
    elif scenario_selector.value == "learning":
        recommendation = mo.md("""
        ### 📚 Learning New Frameworks/Languages
        
        **🏆 BEST CHOICE: Claude Code**
        
        **Why Claude Code Excels:**
        - Explains concepts while implementing working examples
        - Adapts to your existing knowledge and learning style
        - Creates progressively complex examples
        - Connects new concepts to your existing codebase
        
        **Example Command:**
        ```
        > Teach me FastAPI by converting this Flask app to FastAPI. 
          Explain the differences and best practices as you go.
        ```
        
        **Expected Outcome:** Working knowledge with practical implementation in hours vs. weeks
        """)
        
    elif scenario_selector.value == "simple_fix":
        recommendation = mo.md("""
        ### ⚡ Simple Bug Fixes
        
        **🥈 ALTERNATIVE: GitHub Copilot or Manual**
        
        **Why Other Tools Might Be Better:**
        - Claude Code is powerful but may be overkill for simple fixes
        - GitHub Copilot's inline suggestions are faster for single-line changes
        - Manual fixes might be quicker if you already know the solution
        
        **When to Use Claude Code Anyway:**
        - The "simple" fix might have broader implications
        - You want to understand why the bug occurred
        - You want to prevent similar bugs across the codebase
        
        **Example:** Use Claude Code if the bug suggests a pattern that might exist elsewhere
        """)
        
    else:  # exploration
        recommendation = mo.md("""
        ### 🔍 Code Exploration and Understanding
        
        **🏆 BEST CHOICE: Claude Code**
        
        **Why Claude Code Excels:**
        - Provides architectural overviews of complex codebases
        - Explains relationships between components
        - Identifies technical debt and improvement opportunities
        - Creates visual diagrams and documentation
        
        **Example Command:**
        ```
        > Analyze this codebase and explain the authentication flow, 
          highlighting any security concerns or improvement opportunities.
        ```
        
        **Expected Outcome:** Comprehensive understanding in 15 minutes vs. hours of manual exploration
        """)
    
    recommendation
    return recommendation


@app.cell
def __(mo):
    # Real-world success story
    mo.md("""
    ## 📊 Real-World Success Story
    
    **Case Study: Solo Developer Building E-commerce Platform**
    
    **Before Claude Code:**
    - 14 story points per week
    - 3.7 hours per bug fix  
    - 23% pull request rejection rate
    - Project running 2 months behind schedule
    
    **After Claude Code (3 months later):**
    - 37 story points per week (+164% increase)
    - 1.5 hours per bug fix (-60% reduction)
    - 8% pull request rejection rate (-65% improvement)
    - **Completed 1 month ahead of revised schedule**
    
    > *"Claude Code didn't just make me faster - it made me a better developer. 
    > The AI catches edge cases I would miss and suggests architectural improvements 
    > I wouldn't have considered."* - Senior Full-Stack Developer
    """)
    return


@app.cell
def __(mo):
    # Knowledge check
    knowledge_check = mo.ui.dropdown(
        options={
            "question": "❓ Select a question to test your understanding",
            "q1": "What makes Claude Code different from GitHub Copilot?",
            "q2": "When should you use Opus 4 vs Sonnet 4?",
            "q3": "What is Claude Code's context window size?",
            "q4": "Which scenarios benefit most from Claude Code?"
        },
        value="question",
        label="💡 Knowledge Check"
    )
    
    knowledge_check
    return knowledge_check


@app.cell
def __(knowledge_check, mo):
    # Knowledge check answers
    if knowledge_check.value == "q1":
        answer = mo.md("""
        ### ✅ Correct Answer: Agentic vs. Autocomplete
        
        **GitHub Copilot:** Provides intelligent autocomplete suggestions as you type. You drive the architecture and coordinate changes across files.
        
        **Claude Code:** Acts as an autonomous development agent that understands your entire codebase, makes multi-file coordinated changes, and executes complex multi-step tasks through natural language commands.
        
        **Key Difference:** Copilot assists your typing; Claude Code acts as a development partner.
        """)
        
    elif knowledge_check.value == "q2":
        answer = mo.md("""
        ### ✅ Correct Answer: Model Selection Strategy
        
        **Use Sonnet 4 for:**
        - Daily development tasks
        - Standard CRUD operations
        - Bug fixes and routine changes
        - Most web development work
        
        **Use Opus 4 for:**
        - Complex architectural decisions
        - Advanced debugging of intricate systems
        - Large-scale refactoring projects
        - Performance optimization analysis
        - When you need extended reasoning ("ultrathink")
        """)
        
    elif knowledge_check.value == "q3":
        answer = mo.md("""
        ### ✅ Correct Answer: 200K Token Context Window
        
        **200K tokens ≈ 150,000 words**
        
        This means Claude Code can:
        - Analyze entire medium-sized codebases in one pass
        - Maintain context across long development sessions
        - Understand relationships between files automatically
        - No need to manually select or explain code snippets
        
        **Comparison:** Most other AI tools have 4K-32K token limits
        """)
        
    elif knowledge_check.value == "q4":
        answer = mo.md("""
        ### ✅ Correct Answer: High-Impact Scenarios
        
        **Claude Code provides maximum value for:**
        1. **New feature development** - Coordinated multi-file implementation
        2. **Complex debugging** - Deep analysis across entire codebase  
        3. **Large refactoring** - Safe changes across many files
        4. **Learning new technologies** - Guided implementation with explanations
        5. **Code exploration** - Understanding unfamiliar codebases
        
        **Less optimal for:** Simple single-line fixes where other tools are faster
        """)
        
    else:
        answer = mo.md("*Select a question above to see the answer and explanation.*")
    
    answer
    return answer


@app.cell
def __(mo):
    # Next steps and module completion
    mo.md("""
    ## 🎉 Module 1 Complete!
    
    **Congratulations!** You now understand the fundamental paradigm shift that Claude Code represents in software development.
    
    ### Key Takeaways
    ✅ Claude Code is an **autonomous AI development agent**, not just a coding assistant  
    ✅ **200K token context** enables deep codebase understanding  
    ✅ **Multi-file coordination** prevents integration errors  
    ✅ **Productivity improvements** of 150-300% are achievable  
    ✅ **Best for complex tasks** where coordination and context matter most  
    
    ### What's Next?
    
    **Module 2: Setup & Installation** - Get Claude Code running in your development environment with hands-on installation practice and troubleshooting.
    
    **Estimated Time:** 20-25 minutes  
    **Focus:** Practical setup skills and environment configuration
    
    ---
    
    **Ready to transform your development workflow?** Let's move to the installation module and get you set up with Claude Code!
    """)
    return


if __name__ == "__main__":
    app.run()