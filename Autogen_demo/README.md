# 🛡️ Advanced AI Security Analysis Agent

A production-grade security analysis tool powered by AutoGen, designed to detect and remediate both traditional and LLM-specific vulnerabilities in code.

## ✨ Features

### Core Capabilities
- **Comprehensive Vulnerability Detection**: Scans for 15+ vulnerability types including traditional (SQL Injection, XSS, Command Injection) and LLM-specific issues (Prompt Injection, Data Leakage)
- **Automated Fix Generation**: Generates secure replacement code with detailed explanations
- **Reflection and Self-Critique**: Uses advanced reflection patterns for quality assurance
- **Complete Audit Trail**: Generates detailed logs, reports, and fixed code versions
- **Iterative Improvement**: Multiple validation phases ensure high-quality fixes

### Advanced AutoGen Features Used
1. **Nested Chats**: Complex multi-phase workflow packaged in reusable patterns
2. **Tool Functions**: Structured operations for scanning, fixing, and file management
3. **Reflection Pattern**: Self-critique and quality validation
4. **Code Execution**: Safe validation of fixes in isolated environment
5. **Caching**: Efficient LLM response caching for faster analysis

## 🔍 Vulnerability Coverage

### Traditional Security Vulnerabilities
- ✅ Hardcoded Secrets & Credentials
- ✅ SQL Injection
- ✅ Command Injection / RCE
- ✅ Insecure Deserialization
- ✅ Path Traversal
- ✅ XSS (Cross-Site Scripting)
- ✅ Weak Cryptography
- ✅ Missing Authentication
- ✅ Information Disclosure

### LLM-Specific Vulnerabilities
- ✅ Prompt Injection Attacks
- ✅ LLM Data Leakage
- ✅ LLM Denial of Service
- ✅ Insecure LLM Configuration
- ✅ Jailbreak Patterns
- ✅ Context Manipulation

## 📦 Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd advanced-security-agent

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
export OPENAI_API_KEY='your-api-key-here'

# Or create a .env file
echo "OPENAI_API_KEY=your-api-key-here" > .env
```

## 🚀 Quick Start

### Basic Usage

```python
from advanced_security_agent import AdvancedSecurityAgent

# Initialize the agent
agent = AdvancedSecurityAgent()

# Your code to analyze
code = """
import os
from flask import Flask, request

app = Flask(__name__)
PASSWORD = "secret123"  # Hardcoded secret

@app.route('/execute')
def execute():
    cmd = request.args.get('cmd')
    os.system(cmd)  # Command injection
    return "Executed"
"""

# Run analysis
results = agent.analyze_code(code, filename="my_app.py")

# Check outputs
print(f"Session ID: {results['session_id']}")
print(f"Vulnerabilities: {results['scan_results']['summary']['total_vulnerabilities']}")
print(f"Fixed code: {results['files']['fixed']}")
```

### Command Line Usage

```bash
# Run with example code (built-in)
python advanced_security_agent.py

# The agent will:
# 1. Scan the code
# 2. Perform deep analysis
# 3. Generate fixes
# 4. Validate fixes
# 5. Create reflection
# 6. Save all outputs
```

## 📊 Output Files

The agent generates multiple files for each analysis session:

```
security_outputs/
├── {session_id}_original.py      # Original code
├── {session_id}_fixed.py         # Fixed secure code
├── {session_id}_analysis.json    # Complete analysis log
└── {session_id}_report.md        # Detailed markdown report
```

### JSON Log Structure

```json
{
  "session_id": "20241013_143022",
  "filename": "app.py",
  "timestamp": "2024-10-13T14:30:22",
  "code_hash": "abc123...",
  "original_code": "...",
  "phases": {
    "initial_scan": {...},
    "deep_analysis": "...",
    "fixes": "...",
    "fixed_code": "...",
    "validation": "...",
    "reflection": "..."
  }
}
```

## 🔄 Analysis Workflow

```
┌─────────────────────────────────────────────────────────┐
│  PHASE 1: Automated Vulnerability Scan                  │
│  - Pattern matching across 15+ vulnerability types      │
│  - CVSS scoring and severity assessment                 │
└────────────────┬────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│  PHASE 2: Deep Security Analysis (LLM)                  │
│  - Contextual analysis of vulnerabilities               │
│  - LLM-specific vulnerability detection                 │
│  - False positive identification                        │
└────────────────┬────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│  PHASE 3: Security Fix Generation (Nested Chat)         │
│  - Generate secure replacements                         │
│  - Best practice recommendations                        │
│  - Complete code with comments                          │
└────────────────┬────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│  PHASE 4: Fixed Code Creation                           │
│  - Apply all fixes to original code                     │
│  - Maintain functionality                               │
│  - Add security improvements                            │
└────────────────┬────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│  PHASE 5: Validation and Verification                   │
│  - Test fixed code correctness                          │
│  - Verify security improvements                         │
│  - Check for new vulnerabilities                        │
└────────────────┬────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│  PHASE 6: Reflection and Self-Critique                  │
│  - Review analysis quality                              │
│  - Identify missed issues                               │
│  - Provide additional recommendations                   │
└────────────────┬────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│  PHASE 7: Save Outputs and Generate Reports             │
│  - Save original and fixed code                         │
│  - Generate JSON logs                                   │
│  - Create detailed markdown report                      │
└─────────────────────────────────────────────────────────┘
```

## 🎯 Advanced Usage

### Custom Code Analysis

```python
# Analyze specific code
my_code = open("my_app.py").read()
results = agent.analyze_code(my_code, filename="my_app.py")

# Access specific results
vulnerabilities = results['scan_results']['vulnerabilities']
for vuln in vulnerabilities:
    print(f"{vuln['severity']}: {vuln['type']} at line {vuln['line_number']}")
```

### Batch Processing

```python
import glob

agent = AdvancedSecurityAgent()

# Analyze all Python files in a directory
for filepath in glob.glob("src/**/*.py", recursive=True):
    with open(filepath, 'r') as f:
        code = f.read()
    
    results = agent.analyze_code(code, filename=filepath)
    print(f"Analyzed {filepath}: {results['scan_results']['summary']['total_vulnerabilities']} issues found")
```

### Filtering by Severity

```python
results = agent.analyze_code(code)

# Get only critical vulnerabilities
critical = [v for v in results['scan_results']['vulnerabilities'] 
            if v['severity'] == 'CRITICAL']

print(f"Critical issues: {len(critical)}")
for vuln in critical:
    print(f"  - {vuln['type']} at line {vuln['line_number']}")
```

## 🛠️ Configuration

### LLM Configuration

Modify the `llm_config` in the agent initialization:

```python
llm_config = {
    "config_list": [
        {
            "model": "gpt-4",  # or "gpt-3.5-turbo"
            "api_key": os.environ["OPENAI_API_KEY"]
        }
    ],
    "temperature": 0.3,  # Lower = more consistent
    "timeout": 300,
    "cache_seed": None,  # Set to enable caching
}
```

### Custom Vulnerability Patterns

Add your own patterns to `VulnerabilityPatterns.PATTERNS`:

```python
"my_custom_vuln": {
    "patterns": [
        r'my_vulnerable_pattern',
    ],
    "severity": "HIGH",
    "cvss_score": 8.0,
    "cwe": "CWE-XXX",
    "description": "Description of the vulnerability",
    "remediation": "How to fix it"
}
```

## 📈 Example Report

```markdown
# 🛡️ SECURITY ANALYSIS REPORT

**Session ID:** 20241013_143022
**Risk Level:** `CRITICAL`

## Vulnerability Overview
- **Total Vulnerabilities:** 8
- **Critical:** 4
- **High:** 3
- **Medium:** 1

## Detailed Findings

### Hardcoded Secrets
**Finding #1**
- **Severity:** CRITICAL (CVSS: 9.8)
- **Line:** 5
- **Code:** `PASSWORD = "secret123"`
- **Remediation:** Use environment variables

### Command Injection
**Finding #2**
- **Severity:** CRITICAL (CVSS: 10.0)
- **Line:** 10
- **Code:** `os.system(cmd)`
- **Remediation:** Use subprocess with argument lists
```

## 🧪 Testing

The agent includes built-in example code for testing:

```python
python advanced_security_agent.py
```

This will analyze a comprehensive example with multiple vulnerability types and generate all outputs.

## 📝 Best Practices

1. **Review All Fixes**: Always manually review generated fixes before applying
2. **Test Thoroughly**: Test fixed code in a safe environment
3. **Iterative Analysis**: Run multiple times for complex codebases
4. **Version Control**: Keep original code and track changes
5. **Security Testing**: Add security testing to your CI/CD pipeline

## 🔒 Security Considerations

- The agent uses `LocalCommandLineCodeExecutor` by default
- For production, consider using `DockerCommandLineCodeExecutor`
- Always review LLM-generated code before execution
- Keep your OpenAI API key secure
- Limit code execution permissions

## 🐛 Troubleshooting

### Common Issues

**Issue**: "OPENAI_API_KEY not set"
```bash
export OPENAI_API_KEY='your-key-here'
```

**Issue**: "ModuleNotFoundError: No module named 'autogen'"
```bash
pip install pyautogen
```

**Issue**: Agent takes too long
- Reduce the number of max_turns in chat configurations
- Use gpt-3.5-turbo instead of gpt-4
- Enable caching with cache_seed

## 📚 Learn More

- [AutoGen Documentation](https://microsoft.github.io/autogen/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [CWE Database](https://cwe.mitre.org/)
- [LLM Security Best Practices](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Additional vulnerability patterns
- Support for more languages
- Integration with CI/CD tools
- Custom rule definitions
- Performance optimizations

## 📄 License

[Your License Here]

## 🙏 Acknowledgments

- Built with [AutoGen](https://github.com/microsoft/autogen)
- Vulnerability patterns based on OWASP and CWE standards
- LLM security patterns from OWASP Top 10 for LLM Applications

---

**Made with ❤️ by [Your Name]**