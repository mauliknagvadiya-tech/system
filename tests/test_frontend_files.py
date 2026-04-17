import os
import pytest

def test_frontend_structure():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    frontend_dir = os.path.join(root_dir, "frontend")
    
    # 1. Check frontend directory exists
    assert os.path.exists(frontend_dir), "frontend/ directory not found"

    # 2. Check index.html
    index_html = os.path.join(frontend_dir, "index.html")
    assert os.path.exists(index_html), "frontend/index.html missing"
    with open(index_html, "r") as f:
        content = f.read()
        assert '<div id="root"' in content or '<div id="app"' in content

    # 3. Check package.json
    pkg_json = os.path.join(frontend_dir, "package.json")
    assert os.path.exists(pkg_json), "frontend/package.json missing"
    with open(pkg_json, "r") as f:
        content = f.read()
        assert "react" in content.lower()

    # 4. Check main entry points
    main_tsx = os.path.join(frontend_dir, "src", "main.tsx")
    app_tsx = os.path.join(frontend_dir, "src", "App.tsx")
    
    for file_path in [main_tsx, app_tsx]:
        assert os.path.exists(file_path), f"{file_path} missing"
        assert os.path.getsize(file_path) > 0, f"{file_path} is empty"

    # 5. Check for CSS files
    css_found = False
    src_dir = os.path.join(frontend_dir, "src")
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            if file.endswith(".css"):
                css_found = True
                break
    assert css_found, "No .css files found in frontend/src/"

    # 6. Check all .tsx/.jsx files are non-empty
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            if file.endswith((".tsx", ".jsx")):
                full_path = os.path.join(root, file)
                assert os.path.getsize(full_path) > 0, f"{full_path} is empty"