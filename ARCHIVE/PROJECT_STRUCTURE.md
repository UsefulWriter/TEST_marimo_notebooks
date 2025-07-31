# Project Structure - Claude API Marimo Integration

## 🎯 **Active Files**

### **Main Application**
- **`claude_course_marimo_fixed.py`** - ✅ **Working Marimo notebook** with proper variable dependencies
- `claude_api_demo_simple.py` - Simple reference implementation

### **Development Tools**
- `debug_variables.py` - Variable dependency analyzer
- `clear_cache_and_restart.sh` - Cache management script  
- `pre_run_checklist.md` - Troubleshooting guide

### **Documentation**
- `README_API_Integration.md` - Project overview and integration notes
- `PROJECT_STRUCTURE.md` - This file

## 📁 **Organized Folders**

### **`RESEARCH/`** - Reference Materials
- `sources.md` - Marimo documentation links
- `MARIMO_UI_REFERENCE.md` - Working UI patterns and troubleshooting
- `variable_dependency.md` - Variable dependency issue guide
- `claude_code_prd.md` - Product requirements
- `Claude Code Instructional Course Design Guide.md` - Design guide

### **`content/`** - Modular Components
- `api_utils.py` - API utility functions
- `course_content.py` - Course content data

### **`ARCHIVE/`** - Previous Iterations
- Contains 8 outdated files with various issues
- See `ARCHIVE/README.md` for details

### **`__marimo__/`** - Marimo Cache
- `cache/` - Marimo internal cache (cleared regularly)

## 🚀 **Quick Start**

1. **Clear cache and run:**
   ```bash
   ./clear_cache_and_restart.sh
   marimo run claude_course_marimo_fixed.py
   ```

2. **Debug if needed:**
   ```bash
   python debug_variables.py claude_course_marimo_fixed.py
   ```

## 📊 **File Status Summary**

| Status | Count | Description |
|--------|-------|-------------|
| ✅ Active | 5 | Currently used files |
| 📚 Reference | 5 | Documentation and guides |
| 🔧 Tools | 3 | Development and debug tools |
| 📦 Archived | 8 | Previous iterations with issues |

## 🧹 **Cleanup Results**

**Before:** 13 Python files in root directory (cluttered)  
**After:** 2 main Python files in root directory (clean)  
**Archived:** 8 outdated files moved to `ARCHIVE/`

---
**Last Updated:** July 31, 2025  
**Status:** Clean and organized ✅