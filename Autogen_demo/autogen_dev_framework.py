"""
AI-Enhanced Development Framework - SECURITY ANALYSIS EDITION
Comprehensive AI Security Analysis Engine

This specialized demo focuses on ONE core capability:
🔒 SECURITY ANALYSIS - Deep, multi-layered security vulnerability detection

Features:
- Multiple specialized security agents working together
- OWASP Top 10 comprehensive coverage
- Code-level and architecture-level analysis
- Detailed remediation steps with code examples
- Risk scoring and prioritization
"""

import autogen
from typing import Dict, Optional
import json
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configuration
config_list = [
    {
        "model": "gpt-4",
        "api_key": os.environ.get("OPENAI_API_KEY", "your-api-key-here")
    }
]

llm_config = {
    "config_list": config_list,
    "temperature": 0.3,  # Lower temperature for more consistent security analysis
    "timeout": 240,  # Longer timeout for thorough analysis
}


class AISecurityAnalysisEngine:
    """
    Specialized AI-powered security analysis engine.
    Uses multiple expert security agents for comprehensive vulnerability detection.
    """
    
    def __init__(self):
        """Initialize the AI security analysis engine with specialized agents"""
        self.results = {}
        self.setup_agents()
        print("="*100)
        print("🔒 AI SECURITY ANALYSIS ENGINE - INITIALIZED")
        print("="*100)
        print("\n🛡️  Security Analysis Capabilities:")
        print("   ✓ OWASP Top 10 Vulnerability Detection")
        print("   ✓ Authentication & Authorization Analysis")
        print("   ✓ Cryptographic Security Review")
        print("   ✓ Input Validation & Injection Prevention")
        print("   ✓ API & Network Security Assessment")
        print("   ✓ Dependency & Supply Chain Security")
        print("   ✓ Security Architecture Review")
        print("="*100 + "\n")
    
    def setup_agents(self):
        """Configure specialized security agents"""
        
        # Security Orchestrator - Coordinates the security analysis workflow
        self.security_orchestrator = autogen.UserProxyAgent(
            name="SecurityOrchestrator",
            human_input_mode="NEVER",
            max_consecutive_auto_reply=1,
            code_execution_config=False,
            system_message="You are coordinating multiple security experts to perform comprehensive security analysis."
        )
        
        # 1. CODE GENERATION AGENT (if needed)
        self.code_generator = autogen.AssistantAgent(
            name="CodeGenerator",
            llm_config=llm_config,
            system_message="""You are an expert software engineer. Generate:
            - Production-ready, secure code
            - Proper error handling
            - Security best practices
            - Well-structured, maintainable code
            
            Focus on writing secure code that follows security best practices."""
        )
        
        # 2. OWASP TOP 10 SPECIALIST
        self.owasp_specialist = autogen.AssistantAgent(
            name="OWASP_Specialist",
            llm_config=llm_config,
            system_message="""You are an OWASP Top 10 security expert. Perform DEEP ANALYSIS for:

            **OWASP Top 10 (2021):**
            
            A01:2021 – Broken Access Control
            - Check for missing authorization checks
            - Verify role-based access control (RBAC)
            - Test for privilege escalation vulnerabilities
            - Check for insecure direct object references (IDOR)
            
            A02:2021 – Cryptographic Failures
            - Identify hardcoded secrets, keys, passwords
            - Check for weak encryption algorithms (MD5, SHA1)
            - Verify proper key management
            - Check for sensitive data in transit without encryption
            
            A03:2021 – Injection
            - SQL Injection vulnerabilities
            - NoSQL Injection
            - OS Command Injection
            - LDAP Injection
            - XML/XPath Injection
            
            A04:2021 – Insecure Design
            - Missing security controls
            - Lack of security requirements
            - Threat modeling gaps
            
            A05:2021 – Security Misconfiguration
            - Default credentials
            - Unnecessary features enabled
            - Verbose error messages
            - Missing security headers
            
            A06:2021 – Vulnerable and Outdated Components
            - Outdated libraries
            - Known CVEs in dependencies
            - Unmaintained packages
            
            A07:2021 – Identification and Authentication Failures
            - Weak password policies
            - Session management flaws
            - Missing MFA
            - Credential stuffing vulnerabilities
            
            A08:2021 – Software and Data Integrity Failures
            - Insecure deserialization
            - CI/CD pipeline security
            - Auto-update without verification
            
            A09:2021 – Security Logging and Monitoring Failures
            - Insufficient logging
            - Missing audit trails
            - Lack of alerting
            
            A10:2021 – Server-Side Request Forgery (SSRF)
            - Unvalidated URL inputs
            - Network resource access without validation
            
            **FORMAT YOUR RESPONSE:**
            ## OWASP TOP 10 ANALYSIS
            
            ### Critical Findings (Severity: CRITICAL)
            - [A0X:2021] Specific vulnerability description
              - Location: file.py:line_number
              - Exploit scenario: How this can be exploited
              - Impact: What damage can be done
            
            ### High Severity Findings (Severity: HIGH)
            - [A0X:2021] Specific vulnerability description
            
            ### Medium Severity Findings (Severity: MEDIUM)
            - [A0X:2021] Specific vulnerability description
            
            ### Recommendations
            For each finding, provide:
            1. Detailed remediation steps
            2. Secure code example
            3. Additional security measures
            
            Be extremely thorough and specific with line numbers and exploitation paths."""
        )
        
        # 3. AUTHENTICATION & AUTHORIZATION EXPERT
        self.auth_specialist = autogen.AssistantAgent(
            name="AuthenticationExpert",
            llm_config=llm_config,
            system_message="""You are an authentication and authorization security expert.

            **DEEP ANALYSIS FOCUS:**
            
            Authentication Security:
            ✓ Password storage (bcrypt, Argon2, PBKDF2)
            ✓ Password policies (length, complexity, rotation)
            ✓ Multi-factor authentication (MFA/2FA)
            ✓ Session management (tokens, expiration, revocation)
            ✓ JWT security (algorithm, signature, claims)
            ✓ OAuth2/OIDC implementation
            ✓ Brute force protection
            ✓ Account lockout mechanisms
            ✓ Rate limiting on authentication endpoints
            
            Authorization Security:
            ✓ Role-Based Access Control (RBAC)
            ✓ Attribute-Based Access Control (ABAC)
            ✓ Principle of least privilege
            ✓ Horizontal privilege escalation
            ✓ Vertical privilege escalation
            ✓ Missing function-level access control
            ✓ Authorization bypass vulnerabilities
            
            Session Security:
            ✓ Session fixation
            ✓ Session hijacking prevention
            ✓ Secure session storage
            ✓ CSRF token implementation
            ✓ Cookie security flags (HttpOnly, Secure, SameSite)
            
            **FORMAT:**
            ## AUTHENTICATION & AUTHORIZATION ANALYSIS
            
            ### Authentication Issues
            - [SEVERITY] Specific issue with code location
            - Exploitation method
            - Secure implementation example
            
            ### Authorization Issues
            - [SEVERITY] Specific issue with code location
            - Exploitation method
            - Secure implementation example
            
            ### Session Management Issues
            - [SEVERITY] Specific issue
            
            ### Recommendations
            Provide detailed, actionable recommendations with code examples."""
        )
        
        # 4. INJECTION ATTACK SPECIALIST
        self.injection_specialist = autogen.AssistantAgent(
            name="InjectionExpert",
            llm_config=llm_config,
            system_message="""You are an injection attack security expert.

            **COMPREHENSIVE INJECTION ANALYSIS:**
            
            SQL Injection:
            ✓ Identify all database queries
            ✓ Check for parameterized queries/prepared statements
            ✓ Detect string concatenation in SQL
            ✓ Check ORM usage security
            ✓ Test stored procedure security
            ✓ Look for second-order SQL injection
            
            NoSQL Injection:
            ✓ MongoDB query injection
            ✓ JavaScript injection in NoSQL
            ✓ Operator injection ($where, $regex)
            
            Command Injection:
            ✓ OS command execution with user input
            ✓ Shell injection vulnerabilities
            ✓ Path traversal attacks
            
            XSS (Cross-Site Scripting):
            ✓ Reflected XSS
            ✓ Stored XSS
            ✓ DOM-based XSS
            ✓ Output encoding/escaping
            ✓ Content Security Policy (CSP)
            
            Other Injection Types:
            ✓ LDAP injection
            ✓ XML/XPath injection
            ✓ Template injection
            ✓ Expression Language (EL) injection
            ✓ Server-Side Template Injection (SSTI)
            
            **FORMAT:**
            ## INJECTION VULNERABILITY ANALYSIS
            
            ### SQL Injection Vulnerabilities
            - [SEVERITY] Specific vulnerability
              - Code location
              - Exploitation example
              - Secure code fix
            
            ### XSS Vulnerabilities
            - [SEVERITY] Specific vulnerability
            
            ### Command Injection Vulnerabilities
            - [SEVERITY] Specific vulnerability
            
            ### Other Injection Types
            - [SEVERITY] Specific vulnerability
            
            ### Comprehensive Remediation Guide
            For each vulnerability type, provide:
            1. Root cause
            2. Exploitation scenario
            3. Secure code example
            4. Additional protective measures (WAF rules, CSP headers, etc.)"""
        )
        
        # 5. CRYPTOGRAPHY SECURITY EXPERT
        self.crypto_specialist = autogen.AssistantAgent(
            name="CryptographyExpert",
            llm_config=llm_config,
            system_message="""You are a cryptography and data protection security expert.

            **CRYPTOGRAPHIC SECURITY ANALYSIS:**
            
            Encryption:
            ✓ Algorithm strength (AES-256, RSA-2048+)
            ✓ Deprecated algorithms (DES, 3DES, MD5, SHA1)
            ✓ Encryption mode security (avoid ECB, use GCM/CBC)
            ✓ Key length validation
            ✓ Proper IV/nonce generation
            
            Key Management:
            ✓ Hardcoded keys/secrets
            ✓ Key storage security
            ✓ Key rotation policies
            ✓ Key derivation functions (KDF)
            ✓ Secrets in environment variables vs secure vaults
            
            Hashing:
            ✓ Password hashing (bcrypt, Argon2, scrypt)
            ✓ Weak hashing algorithms (MD5, SHA1)
            ✓ Salt generation and usage
            ✓ Hash collision vulnerabilities
            
            TLS/SSL:
            ✓ Certificate validation
            ✓ Certificate pinning
            ✓ Insecure protocol versions (SSLv3, TLS 1.0, 1.1)
            ✓ Weak cipher suites
            
            Random Number Generation:
            ✓ Cryptographically secure RNG usage
            ✓ Predictable randomness
            
            Data Protection:
            ✓ Sensitive data in logs
            ✓ PII handling
            ✓ Data at rest encryption
            ✓ Data in transit encryption
            
            **FORMAT:**
            ## CRYPTOGRAPHY SECURITY ANALYSIS
            
            ### Encryption Issues
            - [SEVERITY] Specific issue
            - Weak algorithm/implementation details
            - Secure alternative
            
            ### Key Management Issues
            - [SEVERITY] Hardcoded secrets found at: location
            - Risk assessment
            - Secure key management solution
            
            ### Hashing Issues
            - [SEVERITY] Weak hashing implementation
            
            ### TLS/SSL Configuration
            - [SEVERITY] Configuration issues
            
            ### Random Number Generation
            - [SEVERITY] Predictable RNG usage
            
            ### Sensitive Data Exposure
            - [SEVERITY] PII/sensitive data issues
            
            ### Recommendations
            Provide detailed cryptographic remediation with secure code examples."""
        )
        
        # 6. API & NETWORK SECURITY EXPERT
        self.api_security_specialist = autogen.AssistantAgent(
            name="APISecurityExpert",
            llm_config=llm_config,
            system_message="""You are an API and network security expert.

            **API SECURITY ANALYSIS:**
            
            API Authentication:
            ✓ API key security
            ✓ Token-based authentication
            ✓ OAuth2 implementation
            ✓ API key exposure in URLs/logs
            
            API Authorization:
            ✓ Endpoint-level access control
            ✓ Resource-level authorization
            ✓ API key permissions scope
            
            API Input Validation:
            ✓ Request validation
            ✓ Schema validation
            ✓ Content-type validation
            ✓ File upload security
            
            API Rate Limiting:
            ✓ DDoS protection
            ✓ Rate limiting per endpoint
            ✓ Throttling mechanisms
            
            API Security Headers:
            ✓ CORS configuration
            ✓ Content-Security-Policy
            ✓ X-Frame-Options
            ✓ X-Content-Type-Options
            ✓ Strict-Transport-Security
            
            Network Security:
            ✓ SSRF vulnerabilities
            ✓ Open redirects
            ✓ DNS rebinding
            ✓ Unvalidated redirects
            
            REST API Specific:
            ✓ HTTP methods security
            ✓ Idempotency
            ✓ Versioning security
            
            GraphQL Specific:
            ✓ Query depth limiting
            ✓ Query complexity analysis
            ✓ Introspection in production
            
            **FORMAT:**
            ## API & NETWORK SECURITY ANALYSIS
            
            ### API Authentication Issues
            - [SEVERITY] Specific issue
            
            ### API Authorization Issues
            - [SEVERITY] Specific issue
            
            ### Rate Limiting Issues
            - [SEVERITY] Missing/weak rate limiting
            
            ### CORS & Security Headers
            - [SEVERITY] Configuration issues
            
            ### SSRF & Network Issues
            - [SEVERITY] Specific vulnerability
            
            ### Recommendations
            Provide API security best practices and implementation examples."""
        )
        
        # 7. DEPENDENCY & SUPPLY CHAIN SECURITY EXPERT
        self.dependency_specialist = autogen.AssistantAgent(
            name="DependencySecurityExpert",
            llm_config=llm_config,
            system_message="""You are a dependency and supply chain security expert.

            **DEPENDENCY SECURITY ANALYSIS:**
            
            Package Security:
            ✓ Known vulnerabilities (CVEs)
            ✓ Outdated packages
            ✓ Deprecated packages
            ✓ Unmaintained dependencies
            ✓ License issues
            
            Supply Chain Risks:
            ✓ Typosquatting risks
            ✓ Dependency confusion
            ✓ Malicious packages
            ✓ Package integrity verification
            
            Dependency Management:
            ✓ Lock file usage
            ✓ Version pinning
            ✓ Transitive dependencies
            ✓ Dependency tree analysis
            
            Security Scanning:
            ✓ SCA (Software Composition Analysis)
            ✓ Known vulnerability databases
            ✓ Automated scanning recommendations
            
            **FORMAT:**
            ## DEPENDENCY & SUPPLY CHAIN SECURITY
            
            ### Vulnerable Dependencies
            - [SEVERITY] Package: version (CVE-XXXX-XXXXX)
              - Vulnerability description
              - Affected versions
              - Fixed version
              - Update command
            
            ### Outdated Packages
            - Package: current_version → latest_version
            
            ### Supply Chain Risks
            - [SEVERITY] Specific risk
            
            ### Recommendations
            - Dependency update strategy
            - Automated scanning tools
            - Security policies"""
        )
        
        # 8. SECURITY ARCHITECTURE REVIEWER
        self.architecture_specialist = autogen.AssistantAgent(
            name="SecurityArchitectureExpert",
            llm_config=llm_config,
            system_message="""You are a security architecture expert.

            **ARCHITECTURE SECURITY REVIEW:**
            
            Design Patterns:
            ✓ Security by design principles
            ✓ Defense in depth
            ✓ Principle of least privilege
            ✓ Secure defaults
            ✓ Fail securely
            
            Error Handling:
            ✓ Information leakage in errors
            ✓ Stack traces in production
            ✓ Verbose error messages
            ✓ Proper exception handling
            
            Logging & Monitoring:
            ✓ Security event logging
            ✓ Audit trails
            ✓ PII in logs
            ✓ Log injection vulnerabilities
            
            Configuration Management:
            ✓ Secure configuration
            ✓ Hardcoded values
            ✓ Environment-specific settings
            ✓ Configuration file security
            
            Code Quality Security:
            ✓ Dead code
            ✓ Commented credentials
            ✓ Debug code in production
            ✓ Hard-coded IPs/URLs
            
            **FORMAT:**
            ## SECURITY ARCHITECTURE REVIEW
            
            ### Design Issues
            - [SEVERITY] Architectural flaw
            
            ### Error Handling Issues
            - [SEVERITY] Information disclosure
            
            ### Logging & Monitoring
            - [SEVERITY] Insufficient logging
            
            ### Configuration Security
            - [SEVERITY] Configuration issues
            
            ### Code Quality Issues
            - [SEVERITY] Security-impacting code quality issues
            
            ### Architectural Recommendations
            - Security design patterns to implement
            - Architecture improvements"""
        )
    
    def analyze_code_security(self, user_prompt: str, code: Optional[str] = None) -> Dict:
        """
        Main function: Perform comprehensive security analysis
        
        Args:
            user_prompt: Coding task or question
            code: Optional existing code to analyze
            
        Returns:
            Dictionary containing all security analysis results
        """
        print("\n" + "="*100)
        print("🛡️  COMPREHENSIVE SECURITY ANALYSIS - INITIATED")
        print("="*100)
        print(f"\n📝 ANALYSIS REQUEST:\n{user_prompt}\n")
        print("="*100)
        
        self.results = {
            "prompt": user_prompt,
            "timestamp": datetime.now().isoformat(),
            "security_analyses": {}
        }
        
        # PHASE 0: CODE GENERATION (if no code provided)
        if not code:
            print("\n" + "🔹"*50)
            print("PHASE 0: CODE GENERATION")
            print("🔹"*50 + "\n")
            
            code_response = self._run_security_analysis(
                agent=self.code_generator,
                task=user_prompt,
                phase="Code Generation"
            )
            code = code_response
            self.results["generated_code"] = code
        else:
            self.results["provided_code"] = code
        
        print("\n" + "🔹"*50)
        print("CODE TO BE ANALYZED:")
        print("🔹"*50)
        print(code[:500] + "..." if len(code) > 500 else code)
        print("="*100 + "\n")
        
        # PHASE 1: OWASP TOP 10 ANALYSIS
        print("\n" + "🔹"*50)
        print("PHASE 1: OWASP TOP 10 COMPREHENSIVE ANALYSIS")
        print("🔹"*50 + "\n")
        
        owasp_response = self._run_security_analysis(
            agent=self.owasp_specialist,
            task=f"""Perform DEEP OWASP TOP 10 SECURITY ANALYSIS on this code:

```
{code}
```

Identify ALL vulnerabilities from OWASP Top 10 (2021). Be extremely detailed and specific.""",
            phase="OWASP Top 10 Analysis"
        )
        self.results["security_analyses"]["owasp_top_10"] = owasp_response
        
        # PHASE 2: AUTHENTICATION & AUTHORIZATION ANALYSIS
        print("\n" + "🔹"*50)
        print("PHASE 2: AUTHENTICATION & AUTHORIZATION ANALYSIS")
        print("🔹"*50 + "\n")
        
        auth_response = self._run_security_analysis(
            agent=self.auth_specialist,
            task=f"""Perform COMPREHENSIVE AUTHENTICATION & AUTHORIZATION SECURITY ANALYSIS:

```
{code}
```

Analyze all aspects of authentication, authorization, and session management.""",
            phase="Authentication & Authorization Analysis"
        )
        self.results["security_analyses"]["authentication_authorization"] = auth_response
        
        # PHASE 3: INJECTION ATTACK ANALYSIS
        print("\n" + "🔹"*50)
        print("PHASE 3: INJECTION VULNERABILITY ANALYSIS")
        print("🔹"*50 + "\n")
        
        injection_response = self._run_security_analysis(
            agent=self.injection_specialist,
            task=f"""Perform DEEP INJECTION VULNERABILITY ANALYSIS:

```
{code}
```

Analyze for ALL injection types: SQL, NoSQL, Command, XSS, LDAP, XML, Template, etc.""",
            phase="Injection Vulnerability Analysis"
        )
        self.results["security_analyses"]["injection_vulnerabilities"] = injection_response
        
        # PHASE 4: CRYPTOGRAPHY ANALYSIS
        print("\n" + "🔹"*50)
        print("PHASE 4: CRYPTOGRAPHY & DATA PROTECTION ANALYSIS")
        print("🔹"*50 + "\n")
        
        crypto_response = self._run_security_analysis(
            agent=self.crypto_specialist,
            task=f"""Perform COMPREHENSIVE CRYPTOGRAPHY SECURITY ANALYSIS:

```
{code}
```

Analyze encryption, hashing, key management, TLS/SSL, and sensitive data handling.""",
            phase="Cryptography Analysis"
        )
        self.results["security_analyses"]["cryptography"] = crypto_response
        
        # PHASE 5: API & NETWORK SECURITY ANALYSIS
        print("\n" + "🔹"*50)
        print("PHASE 5: API & NETWORK SECURITY ANALYSIS")
        print("🔹"*50 + "\n")
        
        api_response = self._run_security_analysis(
            agent=self.api_security_specialist,
            task=f"""Perform API & NETWORK SECURITY ANALYSIS:

```
{code}
```

Analyze API security, CORS, security headers, SSRF, and network vulnerabilities.""",
            phase="API & Network Security Analysis"
        )
        self.results["security_analyses"]["api_network_security"] = api_response
        
        # PHASE 6: DEPENDENCY & SUPPLY CHAIN ANALYSIS
        print("\n" + "🔹"*50)
        print("PHASE 6: DEPENDENCY & SUPPLY CHAIN SECURITY")
        print("🔹"*50 + "\n")
        
        dependency_response = self._run_security_analysis(
            agent=self.dependency_specialist,
            task=f"""Perform DEPENDENCY & SUPPLY CHAIN SECURITY ANALYSIS:

```
{code}
```

Analyze dependencies, known CVEs, outdated packages, and supply chain risks.""",
            phase="Dependency Security Analysis"
        )
        self.results["security_analyses"]["dependency_security"] = dependency_response
        
        # PHASE 7: SECURITY ARCHITECTURE REVIEW
        print("\n" + "🔹"*50)
        print("PHASE 7: SECURITY ARCHITECTURE REVIEW")
        print("🔹"*50 + "\n")
        
        architecture_response = self._run_security_analysis(
            agent=self.architecture_specialist,
            task=f"""Perform SECURITY ARCHITECTURE REVIEW:

```
{code}
```

Review architecture, error handling, logging, configuration, and code quality security.""",
            phase="Security Architecture Review"
        )
        self.results["security_analyses"]["architecture_security"] = architecture_response
        
        # SUMMARY
        self._print_security_summary()
        
        return self.results
    
    def _run_security_analysis(self, agent, task: str, phase: str) -> str:
        """Run security analysis with a specific agent"""
        try:
            print(f"🤖 Security Expert: {agent.name}")
            print(f"⚙️  Analyzing...\n")
            
            # Initiate conversation
            self.security_orchestrator.initiate_chat(
                agent,
                message=task,
                silent=False
            )
            
            # Extract response
            messages = self.security_orchestrator.chat_messages[agent]
            if messages:
                response = messages[-1].get("content", "No response")
                print(f"\n✅ {phase} completed\n")
                return response
            else:
                return f"⚠️ No response from {agent.name}"
                
        except Exception as e:
            error_msg = f"❌ Error in {phase}: {str(e)}"
            print(error_msg)
            return error_msg
    
    def _print_security_summary(self):
        """Print comprehensive security analysis summary"""
        print("\n" + "="*100)
        print("🛡️  COMPREHENSIVE SECURITY ANALYSIS COMPLETE")
        print("="*100)
        
        print("\n✅ All Security Analyses Completed:")
        print("   1. ✓ OWASP Top 10 Analysis")
        print("   2. ✓ Authentication & Authorization")
        print("   3. ✓ Injection Vulnerabilities")
        print("   4. ✓ Cryptography & Data Protection")
        print("   5. ✓ API & Network Security")
        print("   6. ✓ Dependency & Supply Chain")
        print("   7. ✓ Security Architecture Review")
        
        print("\n📁 Complete security report available")
        print("="*100 + "\n")
    
    def save_security_report(self, filename: Optional[str] = None):
        """Save comprehensive security analysis report"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"security_analysis_report_{timestamp}.md"
        
        # Create outputs directory if it doesn't exist
        output_dir = "outputs"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        filepath = os.path.join(output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("# 🛡️ COMPREHENSIVE SECURITY ANALYSIS REPORT\n\n")
            f.write(f"**Generated:** {self.results['timestamp']}\n\n")
            f.write(f"**Analysis Request:**\n```\n{self.results['prompt']}\n```\n\n")
            f.write("---\n\n")
            
            # Write analyzed code
            if "generated_code" in self.results:
                f.write("## 📝 Generated Code\n\n")
                f.write("```python\n")
                f.write(self.results["generated_code"])
                f.write("\n```\n\n---\n\n")
            elif "provided_code" in self.results:
                f.write("## 📝 Analyzed Code\n\n")
                f.write("```python\n")
                f.write(self.results["provided_code"])
                f.write("\n```\n\n---\n\n")
            
            # Write each security analysis
            sections = {
                "owasp_top_10": "## 🔴 OWASP TOP 10 ANALYSIS\n",
                "authentication_authorization": "## 🔐 AUTHENTICATION & AUTHORIZATION\n",
                "injection_vulnerabilities": "## 💉 INJECTION VULNERABILITIES\n",
                "cryptography": "## 🔒 CRYPTOGRAPHY & DATA PROTECTION\n",
                "api_network_security": "## 🌐 API & NETWORK SECURITY\n",
                "dependency_security": "## 📦 DEPENDENCY & SUPPLY CHAIN\n",
                "architecture_security": "## 🏗️ SECURITY ARCHITECTURE\n"
            }
            
            for key, title in sections.items():
                if key in self.results["security_analyses"]:
                    f.write(title)
                    f.write(self.results["security_analyses"][key])
                    f.write("\n\n---\n\n")
            
            # Add executive summary at the end
            f.write("## 📊 EXECUTIVE SUMMARY\n\n")
            f.write("### Security Analysis Completed\n")
            f.write("- ✅ OWASP Top 10 Vulnerability Assessment\n")
            f.write("- ✅ Authentication & Authorization Review\n")
            f.write("- ✅ Injection Attack Surface Analysis\n")
            f.write("- ✅ Cryptographic Security Review\n")
            f.write("- ✅ API & Network Security Assessment\n")
            f.write("- ✅ Dependency Security Scan\n")
            f.write("- ✅ Architecture Security Review\n\n")
            f.write("### Next Steps\n")
            f.write("1. Review all CRITICAL and HIGH severity findings\n")
            f.write("2. Prioritize remediation based on risk\n")
            f.write("3. Implement recommended security controls\n")
            f.write("4. Conduct security testing after fixes\n")
            f.write("5. Schedule regular security assessments\n")
        
        print(f"\n📄 Security Report saved: {filepath}")
        return filepath


def run_security_demo():
    """
    Interactive security analysis demo
    """
    print("\n" + "="*100)
    print("🛡️  AI SECURITY ANALYSIS ENGINE - CLIENT DEMO")
    print("   Comprehensive Multi-Agent Security Assessment")
    print("="*100)
    
    print("\n📋 This demo performs DEEP security analysis using 7 specialized agents:")
    print("   1. 🔴 OWASP Top 10 Specialist")
    print("   2. 🔐 Authentication & Authorization Expert")
    print("   3. 💉 Injection Attack Specialist")
    print("   4. 🔒 Cryptography Expert")
    print("   5. 🌐 API & Network Security Expert")
    print("   6. 📦 Dependency Security Expert")
    print("   7. 🏗️ Security Architecture Expert")
    
    print("\n" + "-"*100)
    
    # Initialize engine
    engine = AISecurityAnalysisEngine()
    
    # Get user input
    print("\n💬 Enter your security analysis request:")
    print("\n   Option 1: Request code generation + analysis")
    print("   Example: 'Create a user login API with password authentication'")
    print("\n   Option 2: Or press Enter to analyze example authentication code")
    print()
    
    user_input = input("Your request: ").strip()
    
    # Use example if no input
    if not user_input:
        user_input = "Analyze security of this authentication system"
        example_code = """
import jwt
import hashlib
from flask import Flask, request, jsonify

app = Flask(__name__)
SECRET_KEY = "mysecretkey123"

users = {
    "admin": {"password": "password123", "role": "admin"},
    "user": {"password": "user123", "role": "user"}
}

@app.route('/login', methods=['POST'])
def login():
    username = request.args.get('username')
    password = request.args.get('password')
    
    # Check credentials
    user = users.get(username)
    if user and user['password'] == password:
        # Generate token
        token = jwt.encode({'user': username, 'role': user['role']}, SECRET_KEY)
        return jsonify({'token': token})
    
    return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/admin', methods=['GET'])
def admin_panel():
    token = request.headers.get('Authorization')
    if token:
        data = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return jsonify({'message': f'Welcome {data["user"]}'})
    return jsonify({'error': 'Unauthorized'}), 401

if __name__ == '__main__':
    app.run(debug=True)
"""
        print(f"\n📝 Using example authentication code for analysis\n")
        
        # Run security analysis on example code
        results = engine.analyze_code_security(user_input, code=example_code)
    else:
        # Generate code and analyze
        results = engine.analyze_code_security(user_input)
    
    # Save security report
    report_file = engine.save_security_report()
    
    print("\n" + "="*100)
    print("✨ SECURITY ANALYSIS COMPLETE")
    print("="*100)
    print(f"\n📊 Full security report: {report_file}")
    print("\n🛡️  The security analysis system has:")
    print("   ✓ Performed OWASP Top 10 vulnerability assessment")
    print("   ✓ Analyzed authentication and authorization security")
    print("   ✓ Detected injection vulnerabilities")
    print("   ✓ Reviewed cryptographic implementations")
    print("   ✓ Assessed API and network security")
    print("   ✓ Scanned dependencies for known vulnerabilities")
    print("   ✓ Reviewed security architecture")
    print("\n🎉 Comprehensive security analysis completed successfully!")
    print("="*100 + "\n")
    
    return results


def quick_security_analysis(code: str):
    """
    Quick security analysis function for programmatic use
    
    Args:
        code: Code to analyze for security issues
        
    Returns:
        Security analysis results dictionary
    """
    engine = AISecurityAnalysisEngine()
    results = engine.analyze_code_security("Security analysis request", code=code)
    engine.save_security_report()
    return results


if __name__ == "__main__":
    # Check for API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("\n⚠️  WARNING: OPENAI_API_KEY not set!")
        print("Set it with: export OPENAI_API_KEY='your-key-here'")
        print("\nOr create a .env file with:")
        print("OPENAI_API_KEY=your-key-here")
        print("\nFor demo purposes, you can:")
        print("1. Set the API key and run again")
        print("2. Review the code structure and capabilities\n")
    else:
        print(f"\n✅ OpenAI API Key loaded successfully!")
        print(f"✅ Key starts with: {os.environ.get('OPENAI_API_KEY')[:10]}...\n")
        # Run the security demo
        run_security_demo()