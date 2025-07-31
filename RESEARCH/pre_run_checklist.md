# Marimo Pre-Run Checklist

## 🧹 **Before Every Run - Cache Clearing**

1. **Kill existing processes:**
   ```bash
   pkill -f "marimo run"
   ```

2. **Clear all caches:**
   ```bash
   ./clear_cache_and_restart.sh
   ```

3. **Verify clean state:**
   ```bash
   ps aux | grep marimo | grep -v grep  # Should return empty
   ```

## 🚀 **Fresh Start Commands**

### Option 1: Default Port
```bash
marimo run claude_course_marimo_fixed.py
```

### Option 2: Fresh Port (Recommended)
```bash
marimo run claude_course_marimo_fixed.py --port $(date +%s | tail -c 4)
```

### Option 3: Specific Port
```bash
marimo run claude_course_marimo_fixed.py --port 8888
```

## ✅ **Verification Steps**

1. **Check no cache conflicts:**
   - Local cache: `/Users/donaldhamilton/PycharmProjects/TEST_Notebook/__marimo__/cache/` should be empty
   - Global cache: `~/.marimo/cache/` should be empty

2. **Check no process conflicts:**
   - No other marimo processes running
   - Port is available

3. **Check file syntax:**
   ```bash
   python -m py_compile claude_course_marimo_fixed.py
   ```

## 🔧 **If Issues Persist**

1. **Try different port:**
   ```bash
   marimo run claude_course_marimo_fixed.py --port 9999
   ```

2. **Check marimo version:**
   ```bash
   marimo --version  # Should be 0.10.6+
   ```

3. **Restart from clean environment:**
   ```bash
   deactivate  # If in virtual environment
   source .venv/bin/activate
   marimo run claude_course_marimo_fixed.py --port 8080
   ```

## 📝 **Common Error Solutions**

- **`NameError: name 'X' is not defined`** → Cache clearing + restart
- **`Received request with invalid server token`** → Kill processes + new port
- **`Figure object has no attribute split`** → Use `mo.as_html(fig)` not `mo.Html(fig)`
- **`dict object has no attribute _clone`** → Use `.batch().form()` pattern

---

**Always run `./clear_cache_and_restart.sh` before testing any changes!**