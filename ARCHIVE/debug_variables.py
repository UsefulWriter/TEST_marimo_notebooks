#!/usr/bin/env python3
"""
Marimo Variable Dependency Debug Tool
Based on /RESEARCH/variable_dependency.md guidelines
"""

import re
import sys

def analyze_marimo_file(filename):
    """Analyze Marimo file for variable dependency issues"""
    
    print(f"🔍 Analyzing {filename} for variable dependency issues...\n")
    
    with open(filename, 'r') as f:
        content = f.read()
    
    # Find all cells and their return statements
    cells = []
    cell_pattern = r'@app\.cell\ndef __\((.*?)\):(.*?)(?=@app\.cell|\Z)'
    
    for i, match in enumerate(re.finditer(cell_pattern, content, re.DOTALL), 1):
        params = [p.strip() for p in match.group(1).split(',') if p.strip()]
        cell_content = match.group(2)
        
        # Find return statement
        return_match = re.search(r'return (.+?)(?:\n|$)', cell_content, re.MULTILINE)
        returns = []
        if return_match:
            return_text = return_match.group(1).strip()
            if return_text.endswith(','):
                return_text = return_text[:-1]
            returns = [r.strip() for r in return_text.split(',') if r.strip()]
        
        cells.append({
            'id': i,
            'params': params,
            'returns': returns,
            'content_preview': cell_content[:100].replace('\n', ' ')
        })
    
    print("📋 Cell Analysis:")
    print("=" * 80)
    
    for cell in cells:
        print(f"Cell {cell['id']}:")
        print(f"  Parameters: {cell['params']}")
        print(f"  Returns:    {cell['returns']}")
        print(f"  Preview:    {cell['content_preview']}...")
        print()
    
    # Check for potential issues
    print("⚠️  Potential Issues:")
    print("=" * 80)
    
    issues_found = False
    
    # Find variables that are returned and used as parameters
    all_returns = {}
    all_params = set()
    
    for cell in cells:
        for ret in cell['returns']:
            if ret in all_returns:
                print(f"❌ DUPLICATE RETURN: '{ret}' returned in multiple cells")
                issues_found = True
            all_returns[ret] = cell['id']
        
        for param in cell['params']:
            all_params.add(param)
    
    # Check for undefined variables
    for param in all_params:
        if param not in all_returns and param not in ['mo', 'requests', '__file__', '__name__']:
            print(f"❌ UNDEFINED PARAMETER: '{param}' used but never returned")
            issues_found = True
    
    # Check for inconsistent return orders (this is the main issue from variable_dependency.md)
    for cell in cells:
        if len(cell['returns']) > 1:
            print(f"⚠️  Cell {cell['id']} returns multiple variables: {cell['returns']}")
            print(f"    Make sure dependent cells import in this exact order!")
    
    if not issues_found:
        print("✅ No obvious variable dependency issues found!")
    
    print("\n🚀 Recommendations:")
    print("1. Always clear cache before testing: ./clear_cache_and_restart.sh")
    print("2. Return variables in consistent order across cells")  
    print("3. Use single variable returns when possible")
    print("4. Document return order in comments")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python debug_variables.py <marimo_file.py>")
        sys.exit(1)
    
    analyze_marimo_file(sys.argv[1])