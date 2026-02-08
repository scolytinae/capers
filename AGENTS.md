# AGENTS.md - Developer Guide for Capers Project

## Project Overview

Capers is a full-stack application with:
- **Backend**: Python 3.13 + Flask (in `capers-back/`)
- **Frontend**: Vue 3 + Vite (in `capers-front/`)

## Build, Lint, and Test Commands

### Backend (capers-back/)

**Setup:**
```bash
cd capers-back
# Using uv (preferred - already configured)
uv sync
```

**Run development server:**
```bash
cd capers-back
python main.py
# Or with flask:
flask run
```

**Run tests:**
```bash
cd capers-back
# No test framework configured yet - use pytest when adding tests:
pytest                          # Run all tests
pytest path/to/test_file.py     # Run single test file
pytest -k test_function_name    # Run specific test by name
pytest -v                       # Verbose output
```

**Linting/Formatting:**
```bash
cd capers-back
# Not configured yet - recommended tools: black, flake8, mypy
```

### Frontend (capers-front/)

**Setup:**
```bash
cd capers-front
npm install
```

**Development server:**
```bash
cd capers-front
npm run dev
```

**Build:**
```bash
cd capers-front
npm run build
```

**Preview production build:**
```bash
cd capers-front
npm run preview
```

**Run tests:**
```bash
cd capers-front
# No test framework configured yet - use vitest when adding:
npm run test              # Run all tests
npm run test -- file.spec.js  # Run single test file
npm run test -- -t "test name" # Run specific test
```

## Code Style Guidelines

### Python Backend

**Imports:**
- Standard library imports first
- Third-party imports second
- Local imports last
- Separated by blank lines
- Example from codebase:
  ```python
  from flask import Flask
  from statistic.statistic import statistic
  ```

**Formatting:**
- Use 4 spaces for indentation
- Class names: PascalCase (e.g., `StatisticCommonApi`, `MethodView`)
- Function/method names: snake_case (e.g., `get`, `as_view`)
- Module names: snake_case (e.g., `statistic_common.py`)
- Constants: UPPER_SNAKE_CASE (e.g., `STRICT_SLASHES`)

**Flask patterns:**
- Use Blueprints for organizing routes (see `statistic/statistic.py`)
- Use MethodView for class-based views (see `StatisticCommonApi`)
- Register blueprints with URL prefixes in main.py
- Set `strict_slashes = False` for flexible URL handling

**File organization:**
- Module structure: package/module_name.py
- Each blueprint in its own directory
- Use `__init__.py` files sparingly (not used in statistic module)

**Error handling:**
- Use Flask's jsonify for JSON responses
- Return appropriate HTTP status codes

**Type hints:**
- Not currently used in codebase but recommended for new code

### Vue Frontend

**Imports:**
- Vue composables and components first
- Router imports second
- Local component imports third
- CSS imports last
- Example from codebase:
  ```javascript
  import { createApp } from 'vue'
  import App from './App.vue'
  import router from './router'
  ```

**Component structure:**
- Use `<script setup>` syntax (Composition API)
- Order: script, template, style
- Example:
  ```vue
  <script setup>
  // imports and logic
  </script>
  
  <template>
    <!-- markup -->
  </template>
  
  <style scoped>
  /* styles */
  </style>
  ```

**Naming conventions:**
- Components: PascalCase (e.g., `StatisticItem.vue`, `StatisticView.vue`)
- Props: camelCase in script, kebab-case in template
- Variables: camelCase (e.g., `items`)

**Routing:**
- Views go in `src/views/`
- Components go in `src/components/`
- Use named routes
- Import views directly (no lazy loading currently)

**Path aliases:**
- Use `@/` for `src/` directory
- Example: `import Component from '@/components/Component.vue'`

## Project-Specific Patterns

### Backend API Structure
- Blueprint-based architecture
- URL pattern: `/statistic/` for list, `/statistic/<entity_name>` for item
- Class-based views inheriting from `MethodView`
- Initialize data in `__init__` method

### Frontend Data Flow
- Props passed as `:data="item"` to child components
- Use `v-for` with `:key` for lists
- RouterView for page rendering

### Configuration
- Backend: Python version pinned to 3.13 (`.python-version`)
- Frontend: Node version >= 20.19.0 || >= 22.12.0
- Backend uses uv for dependency management (`uv.lock`)
- Frontend uses npm (`package-lock.json`)

## Git Workflow

**Version control:**
- Standard git workflow
- Ignored: `.venv/`, `.vscode/`, `node_modules/`, `__pycache__/`

## Additional Notes

- Backend runs on Flask development server (port 5000 by default)
- Frontend runs on Vite dev server (port 5173 by default)
- No CORS configuration visible - add `flask-cors` if needed
- No test coverage currently - add pytest for backend, vitest for frontend
- No linting configured - consider adding black/flake8 for Python, ESLint for JS
