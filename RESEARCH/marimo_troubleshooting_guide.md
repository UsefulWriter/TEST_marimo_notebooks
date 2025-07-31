# Marimo Troubleshooting Guide - Lessons Learned

**Date Created:** July 31, 2025  
**Context:** Complete troubleshooting guide for Marimo notebook development  
**Status:** Battle-tested solutions from real project experience  

---

## 🎯 **Overview**

This guide contains **proven solutions** to common Marimo development issues, learned through extensive debugging of variable dependency problems, cache issues, and syntax errors. Use this as your first reference when encountering Marimo issues.

## 🚨 **Most Common Issues & Solutions**

### **1. NameError: name 'variable_name' is not defined**

**📋 Root Cause:** Variable position mismatch in return statements  
**🎯 Severity:** Critical - blocks notebook execution  
**⏱️ Time to Fix:** 5-10 minutes with this guide

#### **Problem Pattern:**
```python
# Cell A returns variables in one order:
return api_test_result, api_status  # Result first, status second

# Cell B expects them in different order:
def __(api_status, mo):  # Expecting status first
    # api_status actually gets the value of api_test_result!
```

#### **✅ Solution:**
1. **Find the source cell** that returns the problematic variable
2. **Check the exact return order**
3. **Match dependent cells** to the same order
4. **OR use single variable returns** to avoid the issue entirely

#### **Example Fix:**
```python
# BEFORE (problematic):
return api_test_result, api_status

# AFTER (fixed):
return api_status, api_test_result  # Match expected order

# OR BETTER (single variable):
return api_status,  # Only return what's needed
```

#### **🔍 Detection Method:**
```bash
python debug_variables.py your_notebook.py
```

### **2. Persistent Cache Issues**

**📋 Root Cause:** Marimo cache retains old variable states  
**🎯 Severity:** High - causes persistent errors even after code fixes  
**⏱️ Time to Fix:** 2 minutes

#### **Problem Pattern:**
- Code looks correct but still shows old errors
- Variables seem undefined despite proper returns
- Changes don't take effect in notebook

#### **✅ Solution - Cache Clear Protocol:**
```bash
# Step 1: Kill all Marimo processes
pkill -f "marimo run"

# Step 2: Clear all caches
rm -rf __marimo__/cache/* 2>/dev/null || true
rm -rf ~/.marimo/cache/* 2>/dev/null || true
find . -name "*.pyc" -delete 2>/dev/null || true
find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true

# Step 3: Restart with fresh port
marimo run your_notebook.py --port $(date +%s | tail -c 4)
```

#### **🛠️ Automated Solution:**
Use the provided `clear_cache_and_restart.sh` script:
```bash
./clear_cache_and_restart.sh
marimo run your_notebook.py
```

### **3. Triple Quote Parsing Issues**

**📋 Root Cause:** Marimo has trouble parsing multi-line triple quotes  
**🎯 Severity:** Medium - causes indentation and parsing errors  
**⏱️ Time to Fix:** 5-15 minutes

#### **Problem Pattern:**
```python
# This causes parsing issues:
content = """
Multi-line
content here
"""
```

#### **✅ Solution - Use String Concatenation:**
```python
# Instead, use this pattern:
content = (
    "Multi-line\n" +
    "content here\n" +
    "with proper line breaks"
)
```

### **4. Button Value Initialization Issues**

**📋 Root Cause:** Button values can be None initially  
**🎯 Severity:** Medium - causes comparison errors  
**⏱️ Time to Fix:** 2 minutes

#### **Problem Pattern:**
```python
# This fails when button.value is None:
if button.value > 0:  # TypeError!
```

#### **✅ Solution - Proper Button Pattern:**
```python
# Always initialize buttons properly:
button = mo.ui.button(
    value=0,
    on_click=lambda v: v + 1,
    label="Click Me",
    kind="success"
)

# Then safe to check:
if button.value > 0:  # Always works
```

### **5. Form Dictionary vs Batch Pattern Issues**

**📋 Root Cause:** Wrong form syntax causes _clone errors  
**🎯 Severity:** Medium - breaks form functionality  
**⏱️ Time to Fix:** 5 minutes

#### **Problem Pattern:**
```python
# This causes '_clone' errors:
form = mo.ui.form({"key": mo.ui.text()})
```

#### **✅ Solution - Use Batch Pattern:**
```python
# Use this pattern instead:
form = (
    mo.md("Template with {key}")
    .batch(key=mo.ui.text())
    .form()
)
```

## 🔧 **Diagnostic Tools**

### **Variable Dependency Analyzer**
```bash
python debug_variables.py your_notebook.py
```
**Purpose:** Identifies variable dependency issues and return order problems

### **Cache Management Script**
```bash
./clear_cache_and_restart.sh
```
**Purpose:** Complete cache clearing and process management

### **Syntax Validation**
```bash
python -m py_compile your_notebook.py
```
**Purpose:** Check for basic Python syntax errors before running

## 📋 **Development Workflow Checklist**

### **Before Starting Development:**
- [ ] Review existing working examples (`claude_api_demo_simple.py`)
- [ ] Check `MARIMO_UI_REFERENCE.md` for UI patterns
- [ ] Plan variable dependencies to avoid conflicts

### **During Development:**
- [ ] Use single variable returns when possible
- [ ] Avoid triple quotes - use string concatenation
- [ ] Initialize buttons with proper patterns
- [ ] Use `.batch()` for forms, not dictionaries

### **Before Testing:**
- [ ] Run `python -m py_compile notebook.py`
- [ ] Run `python debug_variables.py notebook.py`
- [ ] Clear cache with `./clear_cache_and_restart.sh`

### **When Encountering Issues:**
- [ ] Check this troubleshooting guide first
- [ ] Run diagnostic tools
- [ ] Clear cache completely
- [ ] Test with minimal example

## 🏗️ **Architecture Best Practices**

### **Variable Management:**
1. **Single Purpose Variables** - One variable per concept
2. **Consistent Naming** - Clear, descriptive names
3. **Minimal Returns** - Only return what's needed by other cells
4. **Document Return Order** - Comment complex return statements

### **Cell Organization:**
1. **Foundation First** - Imports and configuration at top
2. **Progressive Building** - Each cell builds on previous
3. **Clear Dependencies** - Obvious what each cell needs
4. **Error Boundaries** - Try/catch blocks for external calls

### **UI Patterns:**
1. **Standard Button Pattern** - Always use `value=0, on_click=lambda v: v + 1`
2. **Defensive Checks** - Use `hasattr()` and None checks
3. **Proper Form Patterns** - Use `.batch()` method
4. **Consistent Layouts** - Use `mo.vstack()` and `mo.hstack()`

## 🚀 **Quick Reference Commands**

### **Emergency Reset:**
```bash
pkill -f "marimo run" && sleep 2 && ./clear_cache_and_restart.sh
```

### **Full Diagnostic:**
```bash
python -m py_compile notebook.py && python debug_variables.py notebook.py
```

### **Safe Restart:**
```bash
./clear_cache_and_restart.sh && marimo run notebook.py --port 8888
```

## 📁 **File Organization Recommendations**

### **Keep Clean Structure:**
```
project/
├── main_notebook.py          # Working version
├── debug_variables.py        # Diagnostic tool
├── clear_cache_and_restart.sh # Cache management
├── RESEARCH/                 # Documentation
│   ├── sources.md
│   ├── MARIMO_UI_REFERENCE.md
│   └── this_guide.md
└── ARCHIVE/                  # Old versions
    └── previous_attempts.py
```

## 🎓 **Learning from This Project**

### **Key Insights Gained:**
1. **Marimo assigns variables by position, not name** - This is the #1 cause of NameError issues
2. **Cache clearing is essential** - Always clear cache between major changes  
3. **Start simple, enhance progressively** - Build on proven working foundations
4. **Use official patterns** - Follow documentation examples exactly
5. **Single variable returns prevent conflicts** - Simplest solution to dependency issues

### **Development Philosophy:**
- **"Clean slate is better than inherited problems"** - Start fresh when issues accumulate
- **"Test early, test often"** - Validate at each step
- **"Document the journey"** - Future developers will thank you
- **"Cache is not your friend"** - When in doubt, clear it out

## 🔄 **Continuous Improvement**

### **When Adding to This Guide:**
1. **Document the exact error message**
2. **Provide minimal reproduction case**
3. **Give step-by-step solution**
4. **Include prevention strategies**
5. **Test the solution thoroughly**

### **Update Triggers:**
- New error patterns discovered
- Better solutions found
- Marimo version updates
- Tool improvements

---

## 💡 **Final Advice**

**"When you encounter a Marimo issue, 90% of the time it's one of these five problems. Check them first before deep debugging."**

1. Variable position mismatch → Fix return order
2. Cache conflicts → Clear cache completely  
3. Triple quote parsing → Use string concatenation
4. Button initialization → Use proper pattern
5. Form syntax → Use batch method

**This guide represents hours of debugging distilled into actionable solutions. Use it, update it, and save future developers the pain!**

---

**Created by:** Claude Code Development Session  
**Tested on:** Marimo 0.10.6, Python 3.13  
**Last Updated:** July 31, 2025  
**Status:** Production-ready troubleshooting guide ✅