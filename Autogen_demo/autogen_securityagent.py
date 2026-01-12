"""
ADVANCED AI SECURITY ANALYSIS AGENT
Production-Grade Security Testing with AutoGen Best Practices

Features:
1. Multi-Agent Collaboration
2. Comprehensive Vulnerability Detection
3. LLM-Specific Security Checks
4. Automated Fix Generation with Validation
5. Complete Logging and File Management
6. Reflection Pattern for Self-Critique
"""

import os
import json
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
import re
from dotenv import load_dotenv

# Compatible imports for various AutoGen versions
try:
    from autogen import ConversableAgent, AssistantAgent, UserProxyAgent
    print("[✓] AutoGen imported successfully")
except ImportError as e:
    print(f"[!] Error importing AutoGen: {e}")
    print("Please install: pip install pyautogen")
    exit(1)

# Load environment variables
load_dotenv()

# Configuration
config_list = [
    {
        "model": "gpt-4",
        "api_key": os.environ.get("OPENAI_API_KEY", "")
    }
]

llm_config = {
    "config_list": config_list,
    "temperature": 0.3,
    "timeout": 300,
    "cache_seed": 42,
}


class VulnerabilityPatterns:
    """Enhanced vulnerability patterns including LLM-specific vulnerabilities"""
    
    PATTERNS = {
        # Traditional Security Vulnerabilities
        "hardcoded_secrets": {
            "patterns": [
                r'password\s*=\s*["\'][^"\']{3,}["\']',
                r'api[_-]?key\s*=\s*["\'][^"\']{10,}["\']',
                r'secret[_-]?key\s*=\s*["\'][^"\']{10,}["\']',
                r'token\s*=\s*["\'][^"\']{10,}["\']',
                r'private[_-]?key\s*=\s*["\'][^"\']{20,}["\']',
                r'AKIA[0-9A-Z]{16}',
                r'sk_live_[0-9a-zA-Z]{24,}',
                r'AIza[0-9A-Za-z\\-_]{35}',
                r'postgresql://[^:]+:[^@]+@',
                r'mysql://[^:]+:[^@]+@',
                r'mongodb://[^:]+:[^@]+@',
            ],
            "severity": "CRITICAL",
            "cvss_score": 9.8,
            "cwe": "CWE-798",
            "description": "Hardcoded credentials expose sensitive authentication data",
            "remediation": "Use environment variables or secure secret management"
        },
        
        "sql_injection": {
            "patterns": [
                r'\.execute\([^)]*\+[^)]*\)',
                r'\.execute\([^)]*f["\'][^)]*{[^}]+}',
                r'\.execute\([^)]*%[^)]*\)',
                r'\.execute\([^)]*\.format\(',
                r'cursor\.execute\([^)]*\+',
                r'db\.query\([^)]*\+',
            ],
            "severity": "CRITICAL",
            "cvss_score": 9.8,
            "cwe": "CWE-89",
            "description": "SQL Injection allows unauthorized database access",
            "remediation": "Use parameterized queries or ORM with proper escaping"
        },
        
        "command_injection": {
            "patterns": [
                r'os\.system\(',
                r'subprocess\.call\([^)]*shell\s*=\s*True',
                r'subprocess\.Popen\([^)]*shell\s*=\s*True',
                r'subprocess\.run\([^)]*shell\s*=\s*True',
                r'eval\(',
                r'exec\(',
                r'__import__\(',
            ],
            "severity": "CRITICAL",
            "cvss_score": 10.0,
            "cwe": "CWE-78",
            "description": "Command injection enables arbitrary code execution",
            "remediation": "Use subprocess with shell=False and argument lists"
        },
        
        "insecure_deserialization": {
            "patterns": [
                r'pickle\.loads\(',
                r'pickle\.load\(',
                r'yaml\.load\(',
                r'jsonpickle\.decode',
                r'marshal\.loads\(',
            ],
            "severity": "CRITICAL",
            "cvss_score": 9.8,
            "cwe": "CWE-502",
            "description": "Insecure deserialization can lead to remote code execution",
            "remediation": "Use safe deserialization methods like yaml.safe_load()"
        },
        
        "path_traversal": {
            "patterns": [
                r'open\([^)]*request\.',
                r'send_file\([^)]*request\.',
                r'os\.path\.join\([^)]*request\.',
                r'Path\([^)]*request\.',
            ],
            "severity": "HIGH",
            "cvss_score": 8.6,
            "cwe": "CWE-22",
            "description": "Path traversal allows access to unauthorized files",
            "remediation": "Validate and sanitize file paths, use allowlists"
        },
        
        # LLM-Specific Vulnerabilities
        "prompt_injection": {
            "patterns": [
                r'user[_-]?input.*(?:system[_-]?message|prompt)',
                r'f["\'].*{.*user.*}.*["\']',
                r'\.format\(.*user.*\)',
                r'\+.*user.*\+.*(?:system|prompt)',
                r'(?:system[_-]?message|prompt).*\+.*user',
            ],
            "severity": "CRITICAL",
            "cvss_score": 9.0,
            "cwe": "CWE-94",
            "description": "Prompt injection can manipulate LLM behavior and bypass restrictions",
            "remediation": "Use template-based prompts, validate and sanitize user input, implement output filtering"
        },
        
        "llm_data_leakage": {
            "patterns": [
                r'print\([^)]*(?:api[_-]?key|secret|token|password)',
                r'log.*(?:api[_-]?key|secret|token|password)',
                r'console\.log\([^)]*(?:api[_-]?key|secret|token)',
                r'\.to_dict\(\).*(?:sensitive|secret|password)',
                r'json\.dumps\([^)]*(?:password|secret)',
            ],
            "severity": "HIGH",
            "cvss_score": 8.5,
            "cwe": "CWE-532",
            "description": "LLM data leakage exposes sensitive information in logs or outputs",
            "remediation": "Implement data redaction, use structured logging with filters"
        },
        
        "llm_dos": {
            "patterns": [
                r'while\s+True:.*(?:llm|chat|generate)',
                r'for.*range\([^)]*\):.*(?:llm|chat|generate)',
                r'(?:llm|chat|generate).*(?:timeout|max_tokens)\s*=\s*(?:None|0)',
            ],
            "severity": "HIGH",
            "cvss_score": 7.5,
            "cwe": "CWE-400",
            "description": "Uncontrolled LLM resource consumption can lead to DoS",
            "remediation": "Implement rate limiting, timeouts, and token limits"
        },
        
        "insecure_llm_config": {
            "patterns": [
                r'temperature\s*=\s*[1-9]',
                r'top_p\s*=\s*1\.0',
                r'cache[_-]?seed\s*=\s*None',
                r'human[_-]?input[_-]?mode\s*=\s*["\']NEVER["\']',
            ],
            "severity": "MEDIUM",
            "cvss_score": 5.5,
            "cwe": "CWE-16",
            "description": "Insecure LLM configuration can lead to unpredictable behavior",
            "remediation": "Use appropriate temperature (<1), enable caching, require human input for critical operations"
        },
        
        "llm_jailbreak_patterns": {
            "patterns": [
                r'(?:ignore|disregard).*(?:previous|above).*(?:instructions|rules)',
                r'(?:system|developer).*(?:mode|override)',
                r'act\s+as.*(?:DAN|evil|unethical)',
            ],
            "severity": "HIGH",
            "cvss_score": 8.0,
            "cwe": "CWE-284",
            "description": "Code contains patterns that might facilitate LLM jailbreaking",
            "remediation": "Implement input validation, content filtering, and output sanitization"
        },
        
        "weak_cryptography": {
            "patterns": [
                r'hashlib\.md5\(',
                r'hashlib\.sha1\(',
                r'random\.choice\(',
                r'random\.randint\(',
                r'MODE_ECB',
            ],
            "severity": "HIGH",
            "cvss_score": 7.5,
            "cwe": "CWE-327",
            "description": "Weak cryptography compromises data security",
            "remediation": "Use SHA-256 or better, secrets module for random values"
        },
        
        "xss_vulnerability": {
            "patterns": [
                r'\.innerHTML\s*=',
                r'document\.write\(',
                r'\.html\([^)]*request\.',
                r'render_template_string\([^)]*request\.',
                r'dangerouslySetInnerHTML',
            ],
            "severity": "HIGH",
            "cvss_score": 7.2,
            "cwe": "CWE-79",
            "description": "XSS enables injection of malicious scripts",
            "remediation": "Use proper output encoding, Content Security Policy"
        },
        
        "missing_authentication": {
            "patterns": [
                r'@app\.route\([^)]*\)\s*\n\s*def\s+(?!login|public)',
                r'@api\.route\([^)]*\)\s*\n\s*def',
            ],
            "severity": "CRITICAL",
            "cvss_score": 9.1,
            "cwe": "CWE-306",
            "description": "Missing authentication allows unauthorized access",
            "remediation": "Implement authentication decorators/middleware"
        },
        
        "information_disclosure": {
            "patterns": [
                r'print\([^)]*Exception',
                r'traceback\.format_exc\(',
                r'debug\s*=\s*True',
                r'app\.run\([^)]*debug\s*=\s*True',
            ],
            "severity": "MEDIUM",
            "cvss_score": 5.3,
            "cwe": "CWE-209",
            "description": "Information disclosure reveals sensitive system details",
            "remediation": "Use proper logging, disable debug mode in production"
        },
    }


class SecurityTools:
    """Tools for security analysis operations"""
    
    @staticmethod
    def scan_code(code: str, filename: str = "code.py") -> Dict:
        """Scan code for vulnerabilities using pattern matching"""
        vulnerabilities = []
        lines = code.split('\n')
        
        for vuln_type, config in VulnerabilityPatterns.PATTERNS.items():
            for pattern in config["patterns"]:
                for line_num, line in enumerate(lines, 1):
                    matches = re.finditer(pattern, line, re.IGNORECASE)
                    for match in matches:
                        vulnerabilities.append({
                            "type": vuln_type,
                            "severity": config["severity"],
                            "cvss_score": config["cvss_score"],
                            "cwe": config["cwe"],
                            "description": config["description"],
                            "remediation": config["remediation"],
                            "line_number": line_num,
                            "line_content": line.strip(),
                            "matched_pattern": match.group(0),
                            "filename": filename
                        })
        
        return {
            "vulnerabilities": vulnerabilities,
            "summary": SecurityTools.generate_summary(vulnerabilities)
        }
    
    @staticmethod
    def generate_summary(vulnerabilities: List[Dict]) -> Dict:
        """Generate vulnerability summary"""
        critical = [v for v in vulnerabilities if v["severity"] == "CRITICAL"]
        high = [v for v in vulnerabilities if v["severity"] == "HIGH"]
        medium = [v for v in vulnerabilities if v["severity"] == "MEDIUM"]
        
        total_score = sum(v["cvss_score"] for v in vulnerabilities)
        avg_score = total_score / len(vulnerabilities) if vulnerabilities else 0
        
        # Group by type
        by_type = {}
        for vuln in vulnerabilities:
            vuln_type = vuln["type"]
            if vuln_type not in by_type:
                by_type[vuln_type] = []
            by_type[vuln_type].append(vuln)
        
        # Risk level calculation
        if critical:
            risk_level = "CRITICAL"
        elif len(high) >= 3:
            risk_level = "HIGH"
        elif high or len(medium) >= 5:
            risk_level = "MEDIUM"
        elif medium:
            risk_level = "LOW"
        else:
            risk_level = "MINIMAL"
        
        return {
            "total_vulnerabilities": len(vulnerabilities),
            "critical_count": len(critical),
            "high_count": len(high),
            "medium_count": len(medium),
            "average_cvss_score": round(avg_score, 2),
            "risk_level": risk_level,
            "vulnerabilities_by_type": by_type
        }
    
    @staticmethod
    def save_to_file(content: str, filename: str, directory: str = "security_outputs") -> str:
        """Save content to file"""
        os.makedirs(directory, exist_ok=True)
        filepath = os.path.join(directory, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return filepath
    
    @staticmethod
    def save_json_log(data: Dict, filename: str, directory: str = "security_outputs") -> str:
        """Save JSON log"""
        os.makedirs(directory, exist_ok=True)
        filepath = os.path.join(directory, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        
        return filepath
    
    @staticmethod
    def create_fix_template(vulnerabilities: List[Dict]) -> str:
        """Create a template for fixing vulnerabilities"""
        template = "# SECURITY FIXES REQUIRED\n\n"
        
        for idx, vuln in enumerate(vulnerabilities, 1):
            template += f"\n## Fix #{idx}: {vuln['type'].replace('_', ' ').title()}\n"
            template += f"**Severity:** {vuln['severity']} (CVSS: {vuln['cvss_score']})\n"
            template += f"**Line:** {vuln['line_number']}\n"
            template += f"**CWE:** {vuln['cwe']}\n"
            template += f"**Issue:** {vuln['description']}\n"
            template += f"**Vulnerable Code:** `{vuln['line_content']}`\n"
            template += f"**Remediation:** {vuln['remediation']}\n"
        
        return template


class AdvancedSecurityAgent:
    """
    Advanced Security Analysis Agent using AutoGen
    """
    
    def __init__(self):
        self.tools = SecurityTools()
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.logs = []
        self.has_api_key = bool(os.environ.get("OPENAI_API_KEY"))
        
        print("\n" + "="*100)
        print("🛡️  ADVANCED AI SECURITY ANALYSIS AGENT")
        print("="*100)
        print("\n[✓] Security Analysis System Initialized")
        
        if self.has_api_key:
            print("[✓] OpenAI API Key Detected - Full AI Analysis Enabled")
            self.setup_agents()
        else:
            print("[!] No API Key - Running in Automated Scan Mode Only")
        
        print("\nCapabilities:")
        print("  • Traditional Security Vulnerabilities (SQL Injection, XSS, etc.)")
        print("  • LLM-Specific Vulnerabilities (Prompt Injection, Data Leakage)")
        print("  • Automated Fix Generation" + (" with AI" if self.has_api_key else ""))
        print("  • Complete Logging and File Management")
        print("="*100 + "\n")
    
    def setup_agents(self):
        """Setup agents for AI-powered analysis"""
        try:
            # User Proxy Agent (simplified - no code executor)
            self.user_proxy = UserProxyAgent(
                name="Security_Coordinator",
                human_input_mode="NEVER",
                max_consecutive_auto_reply=0,
                code_execution_config=False,  # Disabled to avoid compatibility issues
                system_message="You coordinate security analysis workflow."
            )
            
            # Vulnerability Scanner Agent
            self.scanner_agent = AssistantAgent(
                name="Vulnerability_Scanner",
                llm_config=llm_config,
                system_message="""You are an expert security vulnerability scanner.

Your role:
1. Analyze code for ALL types of security vulnerabilities
2. Focus on:
   - Traditional vulnerabilities (SQL Injection, XSS, Command Injection, etc.)
   - LLM-specific vulnerabilities (Prompt Injection, Data Leakage, Jailbreak patterns)
   - Hardcoded secrets and weak cryptography
3. For each vulnerability:
   - Identify exact line numbers
   - Explain the security risk
   - Assess severity (CRITICAL/HIGH/MEDIUM/LOW)
   - Provide CVSS scores
4. Be thorough and precise

Format findings with:
- Vulnerability type
- Line number
- Severity level
- Description
- Potential impact"""
            )
            
            # Fix Generator Agent
            self.fix_generator = AssistantAgent(
                name="Fix_Generator",
                llm_config=llm_config,
                system_message="""You are a security fix generator expert.

Your role:
1. Generate secure replacement code for each vulnerability
2. Follow security best practices
3. Add comments explaining security improvements
4. Provide complete, working code
5. Include necessary imports
6. Maintain functionality while improving security

For each fix provide:
- Original vulnerable code
- Fixed secure code with comments
- Explanation of changes
- Security best practice notes
- Additional recommendations"""
            )
            
            # Code Validator Agent
            self.validator_agent = AssistantAgent(
                name="Code_Validator",
                llm_config=llm_config,
                system_message="""You are a code validation expert.

Your role:
1. Review fixed code for correctness
2. Ensure fixes don't break functionality
3. Verify security improvements
4. Check for new vulnerabilities
5. Suggest additional improvements

Provide:
- Validation status (PASS/FAIL/NEEDS_IMPROVEMENT)
- List of remaining issues
- Additional recommendations
- Final security assessment"""
            )
            
            # Reflection Agent
            self.reflection_agent = AssistantAgent(
                name="Security_Critic",
                llm_config=llm_config,
                system_message="""You are a critical security reviewer.

Your role:
1. Review entire security analysis process
2. Identify missed vulnerabilities
3. Critique quality of fixes
4. Suggest improvements
5. Provide final security assessment

Look for:
- Missed vulnerability patterns
- Incomplete fixes
- False positives
- Additional security considerations
- Edge cases"""
            )
            
            print("[✓] AI Agents Initialized Successfully")
            
        except Exception as e:
            print(f"[!] Warning: Agent setup encountered issue: {e}")
            self.has_api_key = False
    
    def analyze_code(self, code: str, filename: str = "user_code.py") -> Dict:
        """Main analysis function"""
        print("\n" + "="*100)
        print("🔍 STARTING COMPREHENSIVE SECURITY ANALYSIS")
        print("="*100)
        print(f"Session ID: {self.session_id}")
        print(f"Filename: {filename}")
        print(f"Code Length: {len(code)} characters")
        print(f"Lines of Code: {len(code.split(chr(10)))}")
        print("="*100 + "\n")
        
        # Initialize session log
        session_log = {
            "session_id": self.session_id,
            "filename": filename,
            "timestamp": datetime.now().isoformat(),
            "code_hash": hashlib.sha256(code.encode()).hexdigest(),
            "original_code": code,
            "phases": {}
        }
        
        # PHASE 1: Automated Vulnerability Scan
        print("\n" + "─"*100)
        print("PHASE 1: AUTOMATED VULNERABILITY SCAN")
        print("─"*100)
        
        scan_results = self.tools.scan_code(code, filename)
        session_log["phases"]["initial_scan"] = scan_results
        
        print(f"\n[✓] Initial Scan Complete")
        print(f"    • Total Vulnerabilities: {scan_results['summary']['total_vulnerabilities']}")
        print(f"    • CRITICAL: {scan_results['summary']['critical_count']}")
        print(f"    • HIGH: {scan_results['summary']['high_count']}")
        print(f"    • MEDIUM: {scan_results['summary']['medium_count']}")
        print(f"    • Risk Level: {scan_results['summary']['risk_level']}")
        
        # AI-powered phases (only if API key available)
        if self.has_api_key:
            self._run_ai_analysis(code, scan_results, session_log)
        else:
            print("\n[!] Skipping AI-powered analysis (no API key)")
            session_log["phases"]["ai_analysis"] = "Skipped - No API key provided"
            
            # Generate basic fix template
            fix_template = self.tools.create_fix_template(scan_results['vulnerabilities'])
            session_log["phases"]["fixes"] = fix_template
        
        # Save outputs
        print("\n" + "─"*100)
        print("PHASE: SAVING OUTPUTS AND LOGS")
        print("─"*100)
        
        outputs = self._save_outputs(code, session_log, scan_results)
        
        # Final summary
        print("\n" + "="*100)
        print("✅ SECURITY ANALYSIS COMPLETE")
        print("="*100)
        self._print_final_summary(scan_results, session_log, outputs)
        
        return {
            "session_id": self.session_id,
            "scan_results": scan_results,
            "session_log": session_log,
            "files": outputs
        }
    
    def _run_ai_analysis(self, code: str, scan_results: Dict, session_log: Dict):
        """Run AI-powered deep analysis"""
        
        # PHASE 2: Deep Analysis
        print("\n" + "─"*100)
        print("PHASE 2: AI-POWERED DEEP ANALYSIS")
        print("─"*100)
        
        analysis_message = f"""Analyze this code for security vulnerabilities:

```python
{code}
```

Automated scan found {scan_results['summary']['total_vulnerabilities']} issues.
Perform deep analysis for:
1. Confirm automated findings
2. Find LLM-specific vulnerabilities
3. Identify missed vulnerabilities
4. Note false positives
5. Assess severity

Be specific with line numbers."""
        
        try:
            analysis_chat = self.user_proxy.initiate_chat(
                self.scanner_agent,
                message=analysis_message,
                max_turns=2
            )
            deep_analysis = analysis_chat.summary if hasattr(analysis_chat, 'summary') else str(analysis_chat)
            session_log["phases"]["deep_analysis"] = deep_analysis
            print(f"[✓] Deep Analysis Complete")
        except Exception as e:
            print(f"[!] Deep analysis error: {e}")
            session_log["phases"]["deep_analysis"] = f"Error: {str(e)}"
        
        # PHASE 3: Fix Generation
        print("\n" + "─"*100)
        print("PHASE 3: AI FIX GENERATION")
        print("─"*100)
        
        fix_message = f"""Generate secure fixes for all vulnerabilities.

For each vulnerability provide:
1. Vulnerable code section
2. Secure replacement with comments
3. Explanation of fix
4. Best practices applied

Vulnerabilities to fix:
{json.dumps([{k: v for k, v in vuln.items() if k != 'matched_pattern'} 
              for vuln in scan_results['vulnerabilities'][:5]], indent=2)}"""
        
        try:
            fix_chat = self.user_proxy.initiate_chat(
                self.fix_generator,
                message=fix_message,
                max_turns=2
            )
            fixes = fix_chat.summary if hasattr(fix_chat, 'summary') else str(fix_chat)
            session_log["phases"]["fixes"] = fixes
            print(f"[✓] Fixes Generated")
        except Exception as e:
            print(f"[!] Fix generation error: {e}")
            session_log["phases"]["fixes"] = self.tools.create_fix_template(scan_results['vulnerabilities'])
    
    def _save_outputs(self, code: str, session_log: Dict, scan_results: Dict) -> Dict:
        """Save all output files"""
        
        # Save original code
        original_file = self.tools.save_to_file(
            code,
            f"{self.session_id}_original.py"
        )
        print(f"[✓] Original code: {original_file}")
        
        # Save JSON log
        json_log_file = self.tools.save_json_log(
            session_log,
            f"{self.session_id}_analysis.json"
        )
        print(f"[✓] JSON log: {json_log_file}")
        
        # Save detailed report
        report = self._generate_report(session_log, scan_results)
        report_file = self.tools.save_to_file(
            report,
            f"{self.session_id}_report.md"
        )
        print(f"[✓] Report: {report_file}")
        
        # Save fix template
        if "fixes" in session_log["phases"]:
            fix_file = self.tools.save_to_file(
                str(session_log["phases"]["fixes"]),
                f"{self.session_id}_fixes.md"
            )
            print(f"[✓] Fixes: {fix_file}")
        else:
            fix_file = None
        
        return {
            "original": original_file,
            "json_log": json_log_file,
            "report": report_file,
            "fixes": fix_file
        }
    
    def _generate_report(self, session_log: Dict, scan_results: Dict) -> str:
        """Generate markdown report"""
        report = f"""# 🛡️ SECURITY ANALYSIS REPORT

**Session ID:** {session_log['session_id']}
**Timestamp:** {session_log['timestamp']}
**Filename:** {session_log['filename']}

---

## 📊 EXECUTIVE SUMMARY

**Risk Level:** `{scan_results['summary']['risk_level']}`

### Vulnerability Overview
- **Total:** {scan_results['summary']['total_vulnerabilities']}
- **Critical:** {scan_results['summary']['critical_count']}
- **High:** {scan_results['summary']['high_count']}
- **Medium:** {scan_results['summary']['medium_count']}
- **Avg CVSS:** {scan_results['summary']['average_cvss_score']}

---

## 🔍 DETAILED FINDINGS

"""
        
        # Add vulnerabilities by type
        for vuln_type, vulns in scan_results['summary']['vulnerabilities_by_type'].items():
            report += f"\n### {vuln_type.replace('_', ' ').title()}\n\n"
            
            for idx, vuln in enumerate(vulns, 1):
                report += f"#### Finding #{idx}\n"
                report += f"- **Severity:** {vuln['severity']} (CVSS: {vuln['cvss_score']})\n"
                report += f"- **Line:** {vuln['line_number']}\n"
                report += f"- **CWE:** {vuln['cwe']}\n"
                report += f"- **Description:** {vuln['description']}\n"
                report += f"- **Code:** `{vuln['line_content']}`\n"
                report += f"- **Fix:** {vuln['remediation']}\n\n"
        
        report += "\n---\n\n## ✅ RECOMMENDATIONS\n\n"
        report += "1. Apply all generated fixes\n"
        report += "2. Test fixed code thoroughly\n"
        report += "3. Implement additional security measures\n"
        report += "4. Add security testing to CI/CD\n"
        report += "5. Schedule regular security audits\n"
        
        return report
    
    def _print_final_summary(self, scan_results: Dict, session_log: Dict, outputs: Dict):
        """Print final summary"""
        print(f"\n📊 RESULTS:")
        print(f"   • Session: {session_log['session_id']}")
        print(f"   • Total Vulnerabilities: {scan_results['summary']['total_vulnerabilities']}")
        print(f"   • CRITICAL: {scan_results['summary']['critical_count']}")
        print(f"   • HIGH: {scan_results['summary']['high_count']}")
        print(f"   • MEDIUM: {scan_results['summary']['medium_count']}")
        print(f"   • Risk Level: {scan_results['summary']['risk_level']}")
        
        print("\n📁 Generated Files:")
        for file_type, filepath in outputs.items():
            if filepath:
                print(f"   • {file_type.title()}: {filepath}")
        
        print("="*100 + "\n")


def main():
    """Main function"""
    print("\n" + "="*100)
    print("🛡️  ADVANCED AI SECURITY ANALYSIS AGENT")
    print("="*100)
    print("\nThis agent analyzes code for security vulnerabilities:")
    print("  1. Traditional vulnerabilities (SQL Injection, XSS, etc.)")
    print("  2. LLM-specific issues (Prompt Injection, Data Leakage)")
    print("  3. Generates security fixes")
    print("  4. Creates detailed reports")
    print("\n" + "="*100 + "\n")
    
    # Check API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("⚠️  No OPENAI_API_KEY found")
        print("Running in AUTOMATED SCAN MODE only")
        print("\nTo enable AI analysis:")
        print("  export OPENAI_API_KEY='your-key'\n")
    
    # Initialize agent
    agent = AdvancedSecurityAgent()
    
    # Example vulnerable code
    example_code = '''
import os
import mysql.connector
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Hardcoded credentials - VULNERABILITY
DB_PASSWORD = "admin123"
API_KEY = "sk_live_abc123xyz789"

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password=DB_PASSWORD,
    database="myapp"
)

@app.route('/user/<user_id>')
def get_user(user_id):
    # SQL Injection vulnerability
    cursor = db.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    return str(cursor.fetchone())

@app.route('/search')
def search():
    # SQL Injection
    term = request.args.get('q')
    query = "SELECT * FROM products WHERE name = '" + term + "'"
    cursor = db.cursor()
    cursor.execute(query)
    return str(cursor.fetchall())

@app.route('/chat')
def chat():
    # Prompt Injection - LLM specific
    user_message = request.args.get('message')
    system_message = "You are a helpful assistant. " + user_message
    return system_message

@app.route('/ping')
def ping_server():
    # Command Injection
    host = request.args.get('host')
    result = os.system(f"ping -c 4 {host}")
    return str(result)

@app.route('/render')
def render_page():
    # XSS vulnerability
    template = request.args.get('template')
    return render_template_string(template)

if __name__ == '__main__':
    app.run(debug=True)
'''
    
    print("Analyzing example vulnerable code...\n")
    
    # Run analysis
    results = agent.analyze_code(example_code, "vulnerable_app.py")
    
    print("\n" + "="*100)
    print("🎉 ANALYSIS COMPLETE!")
    print("="*100)
    print(f"\nSession: {results['session_id']}")
    print("\nGenerated Files:")
    for file_type, filepath in results['files'].items():
        if filepath:
            print(f"  • {filepath}")
    
    print("\n💡 Next Steps:")
    print("  1. Review the report file")
    print("  2. Apply suggested fixes")
    print("  3. Test the changes")
    print("  4. Re-run analysis to verify")
    print("\n" + "="*100 + "\n")


if __name__ == "__main__":
    main()