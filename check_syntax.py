import ast
import os

def check_syntax(file_path):
    """Check Python file for syntax errors"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        ast.parse(content)
        return True, "✅ Syntax OK"
    except SyntaxError as e:
        return False, f"❌ Syntax Error: {e}"
    except Exception as e:
        return False, f"❌ Error: {e}"

# List of Python files to check
files_to_check = [
    'run.py',
    'app/__init__.py',
    'app/models.py',
    'app/forms.py',
    'app/data_persistence.py',
    'app/routes/user_routes.py',
    'app/routes/admin_routes.py',
    'app/routes/agent_routes.py'
]

print("🔍 Checking syntax of Python files...")
print("=" * 50)

all_good = True
for file_path in files_to_check:
    if os.path.exists(file_path):
        is_valid, message = check_syntax(file_path)
        print(f"{file_path:<35} {message}")
        if not is_valid:
            all_good = False
    else:
        print(f"{file_path:<35} ❌ File not found")
        all_good = False

print("=" * 50)
if all_good:
    print("🎉 All files have valid syntax!")
else:
    print("⚠️  Some files have syntax errors!")
