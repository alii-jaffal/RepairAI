# 🤖 RepairAI

An AI-powered coding agent that can **inspect, run, debug, and repair code automatically**.  
It takes **natural language instructions**, uses tools to explore a project, executes files, and applies fixes until the problem is resolved.  

---

## ✨ Features
- 🔍 Inspect project structure and file contents  
- ▶️ Run Python files with custom arguments  
- 📝 Modify and write new code files  
- 🛠️ Debug broken projects by reproducing errors  
- ✅ Apply self-healing fixes and verify correctness  

---

## 🚀 Demo
![RepairAI Interface](screenshot.png)
### Intentional Bug
We broke the calculator project so it evaluated `3 + 7 * 2` as `20` (wrong, because of left-to-right evaluation).

uv run calculator/main.py "3 + 7 * 2"
# Output:
# ┌─────────────┐
# │  3 + 7 * 2  │
# │             │
# │  =          │
# │             │
# │  20         │
# └─────────────┘

### Natural Language Fix
We asked the agent in plain English:
uv run main.py "my calculator is broken, 3 + 7 * 2 should not equal 20 fix it for me"

The agent:
1. Scanned files with `get_files_info` and `get_file_content`.  
2. Reproduced the bug with `run_python_file`.  
3. Patched the calculator logic with `write_file`.  
4. Re-ran multiple times until the result was correct.  

### Fixed Result
uv run calculator/main.py "3 + 7 * 2"
# Output:
# ┌─────────────┐
# │  3 + 7 * 2  │
# │             │
# │  =          │
# │             │
# │  17         │
# └─────────────┘

---

## 🛠️ Tech Stack
- **Python 3.11+**  
- **Google GenAI SDK** (function calling, content schemas)  
- **Subprocess & File I/O tools**  

---

## 📂 Repo Structure
RepairAI/
│── main.py                  # Main agent loop
│── functions/               # Tool implementations
│   ├── get_file_content.py
│   ├── get_files_info.py
│   ├── run_python_file.py
│   ├── write_file.py
│── calculator/              # Example project under test
│   ├── main.py
│   ├── pkg/
│   └── tests.py

---

## 📖 How It Works
1. **Natural Language Input** → User gives a plain instruction.  
2. **Agent Planning** → LLM decides which tools to call.  
3. **Execution** → Functions run (read files, execute code, etc.).  
4. **Repair** → Agent modifies code if needed.  
5. **Validation** → Runs project again to confirm fix.  

---

## 🔮 Future Ideas
- Add **unit test generation** to validate fixes.  
- Expand beyond calculators to **web apps, APIs, ML models**.  
- Integrate with **Git commits** so fixes are versioned.  

---

## 📜 License
MIT License – free to use, modify, and distribute.  
