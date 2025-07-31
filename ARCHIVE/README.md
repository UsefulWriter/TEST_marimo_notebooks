# ARCHIVE - Outdated Project Files

This folder contains previous iterations and experimental versions of the Claude API integration project.

## 📁 Archived Files

### **Problematic Versions (had variable dependency issues)**
- `claude_course_marimo_native.py` - Original version with NameError issues
- `claude_course_separated.py` - Separated components approach

### **Development Iterations**
- `claude_code_module_01.py` - Early version 
- `claude_code_module_01_fixed.py` - Intermediate fix attempt
- `claude_code_module_01_no_quotes.py` - Experimental triple-quote removal
- `claude_code_module_01_real_api.py` - API integration attempt

### **Early Experiments**
- `01_what_is_claude_code.py` - Initial test file
- `marimo_sampler.py` - Old Marimo sampler code

## ✅ **Current Active Files (in main directory)**
- **`claude_course_marimo_fixed.py`** - Working version with proper variable dependencies
- **`claude_api_demo_simple.py`** - Simple working demo (kept as reference)
- **`debug_variables.py`** - Debugging tool for variable dependency analysis
- **`clear_cache_and_restart.sh`** - Cache management script

## 🔄 **Why These Were Archived**
All archived files had one or more of these issues:
1. **Variable dependency errors** - Marimo variable position mismatches
2. **Cache-related problems** - Persistent state issues
3. **Triple quote syntax issues** - Marimo parsing problems
4. **Superseded by better versions** - Improved implementations available

## 📚 **Learning From These Files**
These archives demonstrate the evolution of understanding:
- Marimo's variable dependency system (position-based, not name-based)
- Importance of cache clearing between iterations
- Proper Marimo syntax patterns and best practices

---
**Archive Created:** July 31, 2025  
**Reason:** Project cleanup after successful variable dependency fix