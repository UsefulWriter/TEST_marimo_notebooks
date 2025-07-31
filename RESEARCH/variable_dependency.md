# Marimo Variable Dependency Issue Reference Guide
** Issue
Type: ** Runtime
Error - Undefined
Variable
Marimo
Notebook
Development
** Error
Pattern: ** `NameError: name
'variable_name' is not defined
`
** Root
Cause: ** Variable
Return
Order
Mismatch ** Context: **
## Problem Description
When
developing
Marimo
notebooks, variables
must
be
returned
from cells in the ** exact
same
order ** that
later
cells
expect
to
import them.A

mismatch in this
order
causes
undefined
variable
errors, even
when
the
variable
appears
to
be
defined.
## The Issue Mechanism
** How
Marimo
Variable
Dependencies
Work: **
1.
Cells
return multiple
variables: `
return var1, var2, var3
`
2.
Dependent
cells
import them: `


def __(var1, var2, var3): `


3. ** Order
must
match
exactly ** - Marimo
assigns
by
position, not name

** What
Goes
Wrong: **
``` python
# Cell A returns:
return api_test_result, api_status  # Result first, status second


# Cell B expects:
def __(api_status, mo):  # Expecting status first
    # api_status actually gets the value of api_test_result
    if api_status == "connected":  # This fails - wrong data type


```
## Specific Error Pattern
** Terminal
Output: **
```
NameError: name
'api_status' is not defined
[E 250731 15: 0
9: 14
ops: 299] marimo
came
across
the
undefined
variable
`api_status`
during
runtime
```
** Root
Cause: ** The
variable is actually
defined, but
it
contains
the
wrong
value
due
to
return order
mismatch, causing
downstream
logic
to
fail.
`api_status`
## Solution Pattern
** Step
1: Identify
the
Source
Cell ** Find
the
cell
that
returns
the
problematic
variable:
``` python


@app.cell
def __(API_CONFIG, api_key_input, mo, test_api_button, test_claude_api):
    # Logic that sets api_status...

    # CHECK THIS LINE - order matters!
    return api_test_result, api_status  # ← PROBLEM: Wrong order


```
** Step
2: Fix
the
Return
Order ** Match
the
return order
to
how
other
cells
expect
it:
``` python


@app.cell
def __(API_CONFIG, api_key_input, mo, test_api_button, test_claude_api):
    # Same logic...

    # FIX: Put api_status first
    return api_status, api_test_result  # ← CORRECT ORDER


```
** Step
3: Verify
Dependent
Cells ** Ensure
all
cells
that
use
these
variables
import them in the
correct
order:
``` python


@app.cell
def __(api_status, mo):  # ← Expecting api_status first


# This will now work correctly
```
## Prevention Strategies
### 1. Consistent Naming Convention
Use
a
consistent
order
across
your
notebook:
``` python
# Always return status variables first
return status, result, data
return api_status, api_result, user_data
```
### 2. Single Variable Returns When Possible
Reduce
complexity
by
returning
one
variable
per
cell:
``` python


@app.cell
def __():
    api_status = "not_tested"
    return api_status,  # Single variable - no order issues


@app.cell
def __():
    api_result = mo.md("Ready to test")
    return api_result,


```
### 3. Explicit Variable Documentation
Document
return order in comments:
``` python


@app.cell
def __(test_button, api_key):
    # Process API test logic...

    # Returns: (status_string, result_markdown_object)
    return api_status, api_test_result


```
## Debugging Checklist
When
encountering
undefined
variable
errors in Marimo:
- [] ** Check
return statement
order ** in the
cell
that
defines
the
variable
- [] ** Verify
import order ** in cells
that
use
the
variable
- [] ** Confirm
variable
names ** are
spelled
consistently
- [] ** Test
with single variable returns ** to isolate the issue
- [] ** Add
defensive
coding ** - check if variables
exist
before
using
them

## Common Marimo Patterns to Avoid
** ❌ Inconsistent
Return
Orders: **
``` python
# Cell 1
return status, result

# Cell 2  
return result, status  # Different order - causes confusion
```
** ❌ Assuming
Variable
Availability: **
``` python


@app.cell
def __(user_data):
    # user_data might not exist yet
    name = user_data.get('name')  # Could fail


```
** ✅ Defensive
Variable
Handling: **
``` python


@app.cell
def __(user_data):
    if hasattr(user_data, 'value') and user_data.value:
        name = user_data.value.get('name', 'Unknown')
    else:
        name = 'Unknown'


```
## Testing Your Fix
After
correcting
the
return order:
1. ** Restart
the
Marimo
kernel ** completely
2. ** Run
cells in sequence **
from top to

bottom
3. ** Verify
no
undefined
variable
errors ** appear
4. ** Test
interactive
components ** to
ensure
they
work as expected

This
issue is particularly
common
when
copying
code
between
Marimo
notebooks or when
refactoring
cell
dependencies.Always
maintain
consistent
variable
return ordering
throughout
your
notebook.
