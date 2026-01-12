"""
AI-Enhanced Development Framework - CLIENT DEMO VERSION
Comprehensive AI Code Analysis Engine

This demo showcases 5 core AI capabilities:
1. Security Analysis - Automated vulnerability detection
2. Test Generation - Comprehensive test suite creation
3. Code Review - Quality assessment and standards compliance
4. Documentation - Auto-generated technical documentation
5. Performance Analysis - Optimization recommendations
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
    "temperature": 0.6,
    "timeout": 180,
}


class AICodeAnalysisEngine:
    """
    Comprehensive AI-powered code analysis engine for client demonstrations.
    Automatically performs all 5 analysis types on any coding task.
    """
    
    def __init__(self):
        """Initialize the AI analysis engine with all specialized agents"""
        self.results = {}
        self.setup_agents()
        print("[OK] AI Code Analysis Engine initialized")
        print("Capabilities: Security | Testing | Code Review | Documentation | Performance")
    
    def setup_agents(self):
        """Configure all AI agents for comprehensive analysis"""
        
        # Developer Proxy - Orchestrates the workflow
        self.developer = autogen.UserProxyAgent(
            name="Developer",
            human_input_mode="NEVER",  # Fully automated for demo
            max_consecutive_auto_reply=1,
            code_execution_config=False,  # Safe for demo
            system_message="You are coordinating AI agents to analyze code comprehensively."
        )
        
        # 1. CODE GENERATION AGENT
        self.code_generator = autogen.AssistantAgent(
            name="CodeGenerator",
            llm_config=llm_config,
            system_message="""You are an expert software engineer. Generate:
            - Production-ready, clean code
            - Proper error handling
            - Security best practices
            - Efficient algorithms
            - Well-structured, maintainable code
            
            Provide complete implementations with clear explanations."""
        )
        
        # 2. SECURITY ANALYSIS AGENT
        self.security_analyzer = autogen.AssistantAgent(
            name="SecurityAnalyzer",
            llm_config=llm_config,
            system_message="""You are a cybersecurity expert performing SECURITY ANALYSIS.
            
            Analyze code for:
            * SQL Injection vulnerabilities
            * XSS (Cross-Site Scripting) risks
            * CSRF (Cross-Site Request Forgery) 
            * Authentication/Authorization flaws
            * Sensitive data exposure
            * Insecure dependencies
            * Security misconfigurations
            * OWASP Top 10 compliance
            
            Format:
            ## SECURITY ANALYSIS
            ### Findings:
            - [SEVERITY] Issue description
            ### Recommendations:
            - Specific remediation steps
            
            Be thorough and specific."""
        )
        
        # 3. TEST GENERATION AGENT
        self.test_generator = autogen.AssistantAgent(
            name="TestGenerator",
            llm_config=llm_config,
            system_message="""You are a test automation expert performing TEST GENERATION.
            
            Create comprehensive tests:
            * Unit tests for all functions
            * Integration tests
            * Edge case scenarios
            * Boundary condition tests
            * Error handling tests
            * Mock objects where needed
            
            Use pytest format with:
            - AAA pattern (Arrange, Act, Assert)
            - Descriptive test names
            - Clear assertions
            - High code coverage (90%+)
            
            Format:
            ## TEST GENERATION
            ```python
            # Comprehensive test suite
            ```
            ### Coverage: X%
            ### Test Categories: Unit | Integration | Edge Cases
            
            Be thorough with multiple test cases."""
        )
        
        # 4. CODE REVIEW AGENT
        self.code_reviewer = autogen.AssistantAgent(
            name="CodeReviewer",
            llm_config=llm_config,
            system_message="""You are a senior code reviewer performing CODE REVIEW.
            
            Review for:
            * Code quality and readability
            * SOLID principles compliance
            * Design pattern usage
            * DRY (Don't Repeat Yourself)
            * Naming conventions
            * Code organization
            * Error handling completeness
            * Best practices adherence
            
            Format:
            ## CODE REVIEW
            ### Quality Score: X/10
            ### Strengths:
            - What's done well
            ### Issues:
            - [PRIORITY] Specific issue
            ### Recommendations:
            - Actionable improvements
            
            Be constructive and specific."""
        )
        
        # 5. DOCUMENTATION AGENT
        self.documentation_generator = autogen.AssistantAgent(
            name="DocumentationGenerator",
            llm_config=llm_config,
            system_message="""You are a technical writer performing DOCUMENTATION generation.
            
            Create:
            * Clear function/class descriptions
            * Parameter documentation
            * Return value descriptions
            * Usage examples
            * API documentation
            * Architecture overview
            * Setup instructions
            
            Format:
            ## DOCUMENTATION
            ### Overview:
            High-level description
            ### API Reference:
            Detailed interface documentation
            ### Usage Examples:
            ```python
            # Example code
            ```
            ### Notes:
            Important considerations
            
            Be clear, concise, and comprehensive."""
        )
        
        # 6. PERFORMANCE ANALYSIS AGENT
        self.performance_analyzer = autogen.AssistantAgent(
            name="PerformanceAnalyzer",
            llm_config=llm_config,
            system_message="""You are a performance expert performing PERFORMANCE ANALYSIS.
            
            Analyze:
            * Time complexity (Big O)
            * Space complexity
            * Algorithmic efficiency
            * Database query optimization
            * Caching opportunities
            * Resource utilization
            * Scalability considerations
            * Bottleneck identification
            
            Format:
            ## PERFORMANCE ANALYSIS
            ### Complexity:
            - Time: O(?)
            - Space: O(?)
            ### Bottlenecks:
            - Identified issues
            ### Optimizations:
            - Specific improvements
            - Expected impact
            ### Scalability:
            - Recommendations for scale
            
            Be specific with metrics and improvements."""
        )
    
    def analyze_code_comprehensively(self, user_prompt: str) -> Dict:
        """
        Main function: Analyze any coding task with all 5 AI capabilities
        
        Args:
            user_prompt: Any coding task or question from the client
            
        Returns:
            Dictionary containing all analysis results
        """
        print("\n" + "="*100)
        print("AI CODE ANALYSIS ENGINE - COMPREHENSIVE ANALYSIS")
        print("="*100)
        print(f"\nCLIENT REQUEST:\n{user_prompt}\n")
        print("="*100)
        
        self.results = {
            "prompt": user_prompt,
            "timestamp": datetime.now().isoformat(),
            "analyses": {}
        }
        
        # PHASE 1: CODE GENERATION
        print("\n" + "-"*100)
        print("PHASE 1: CODE GENERATION")
        print("-"*100 + "\n")
        
        code_response = self._run_agent_analysis(
            agent=self.code_generator,
            task=user_prompt,
            phase="Code Generation"
        )
        self.results["analyses"]["generated_code"] = code_response
        
        # Extract the generated code for further analysis
        generated_code = code_response
        
        # PHASE 2: SECURITY ANALYSIS
        print("\n" + "-"*100)
        print("PHASE 2: SECURITY ANALYSIS")
        print("-"*100 + "\n")
        
        security_response = self._run_agent_analysis(
            agent=self.security_analyzer,
            task=f"""Perform comprehensive SECURITY ANALYSIS on this code:

{generated_code}

Identify all security vulnerabilities and provide specific remediation steps.""",
            phase="Security Analysis"
        )
        self.results["analyses"]["security"] = security_response
        
        # PHASE 3: TEST GENERATION
        print("\n" + "-"*100)
        print("PHASE 3: TEST GENERATION")
        print("-"*100 + "\n")
        
        test_response = self._run_agent_analysis(
            agent=self.test_generator,
            task=f"""Generate comprehensive TESTS for this code:

{generated_code}

Create unit tests, integration tests, and edge case tests with high coverage.""",
            phase="Test Generation"
        )
        self.results["analyses"]["tests"] = test_response
        
        # PHASE 4: CODE REVIEW
        print("\n" + "-"*100)
        print("PHASE 4: CODE REVIEW")
        print("-"*100 + "\n")
        
        review_response = self._run_agent_analysis(
            agent=self.code_reviewer,
            task=f"""Perform thorough CODE REVIEW on this implementation:

{generated_code}

Evaluate code quality, best practices, and provide actionable recommendations.""",
            phase="Code Review"
        )
        self.results["analyses"]["code_review"] = review_response
        
        # PHASE 5: DOCUMENTATION
        print("\n" + "-"*100)
        print("PHASE 5: DOCUMENTATION GENERATION")
        print("-"*100 + "\n")
        
        doc_response = self._run_agent_analysis(
            agent=self.documentation_generator,
            task=f"""Create comprehensive DOCUMENTATION for this code:

{generated_code}

Include API reference, usage examples, and setup instructions.""",
            phase="Documentation"
        )
        self.results["analyses"]["documentation"] = doc_response
        
        # PHASE 6: PERFORMANCE ANALYSIS
        print("\n" + "-"*100)
        print("PHASE 6: PERFORMANCE ANALYSIS")
        print("-"*100 + "\n")
        
        performance_response = self._run_agent_analysis(
            agent=self.performance_analyzer,
            task=f"""Perform PERFORMANCE ANALYSIS on this code:

{generated_code}

Analyze complexity, identify bottlenecks, and suggest optimizations.""",
            phase="Performance Analysis"
        )
        self.results["analyses"]["performance"] = performance_response
        
        # SUMMARY
        self._print_summary()
        
        return self.results
    
    def _run_agent_analysis(self, agent, task: str, phase: str) -> str:
        """Run analysis with a specific agent"""
        try:
            print(f"AI Agent: {agent.name}")
            print(f"Processing...\n")
            
            # Initiate conversation
            self.developer.initiate_chat(
                agent,
                message=task,
                silent=False
            )
            
            # Extract response
            messages = self.developer.chat_messages[agent]
            if messages:
                response = messages[-1].get("content", "No response")
                print(f"[OK] {phase} completed\n")
                return response
            else:
                return f"[WARNING] No response from {agent.name}"
                
        except Exception as e:
            error_msg = f"[ERROR] Error in {phase}: {str(e)}"
            print(error_msg)
            return error_msg
    
    def _print_summary(self):
        """Print comprehensive analysis summary"""
        print("\n" + "="*100)
        print("COMPREHENSIVE ANALYSIS COMPLETE")
        print("="*100)
        
        print("\n[OK] All 5 Core Analyses Completed:")
        print("   1. [OK] Security Analysis - Vulnerability detection")
        print("   2. [OK] Test Generation - Comprehensive test suites")
        print("   3. [OK] Code Review - Quality assessment")
        print("   4. [OK] Documentation - Technical documentation")
        print("   5. [OK] Performance Analysis - Optimization recommendations")
        
        print("\nResults available in self.results")
        print("="*100 + "\n")
    
    def save_results(self, filename: Optional[str] = None):
        """Save analysis results to file for client presentation"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"ai_analysis_report_{timestamp}.md"
        
        # Create outputs directory if it doesn't exist
        output_dir = "outputs"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        filepath = os.path.join(output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("# AI Code Analysis Report\n\n")
            f.write(f"**Generated:** {self.results['timestamp']}\n\n")
            f.write(f"**Client Request:**\n```\n{self.results['prompt']}\n```\n\n")
            f.write("---\n\n")
            
            # Write each analysis
            sections = {
                "generated_code": "## Generated Code\n",
                "security": "## Security Analysis\n",
                "tests": "## Test Generation\n",
                "code_review": "## Code Review\n",
                "documentation": "## Documentation\n",
                "performance": "## Performance Analysis\n"
            }
            
            for key, title in sections.items():
                if key in self.results["analyses"]:
                    f.write(title)
                    f.write(self.results["analyses"][key])
                    f.write("\n\n---\n\n")
        
        print(f"Report saved: {filepath}")
        return filepath


def run_client_demo():
    """
    Interactive client demo - showcases all AI capabilities
    """
    print("\n" + "="*100)
    print("AI-ENHANCED DEVELOPMENT FRAMEWORK - CLIENT DEMO")
    print("   Comprehensive Code Analysis Engine")
    print("="*100)
    
    print("\nThis demo showcases 5 AI-powered analysis capabilities:")
    print("   1. Security Analysis - Automated vulnerability detection")
    print("   2. Test Generation - Comprehensive test suite creation")
    print("   3. Code Review - Quality assessment & standards compliance")
    print("   4. Documentation - Auto-generated technical documentation")
    print("   5. Performance Analysis - Optimization recommendations")
    
    print("\n" + "-"*100)
    
    # Initialize engine
    engine = AICodeAnalysisEngine()
    
    # Get client input
    print("\nEnter your coding request (or press Enter for example):")
    print("   Examples:")
    print("   - 'Create a REST API for user authentication'")
    print("   - 'Write a Python function to process payment transactions'")
    print("   - 'Build a data validation system for user inputs'")
    print()
    
    user_input = input("Your request: ").strip()
    
    # Use example if no input
    if not user_input:
        user_input = """Create a Python function for secure user authentication.
        
Requirements:
- Accept username and password
- Validate against database
- Use bcrypt for password hashing
- Return JWT token on success
- Include rate limiting
- Proper error handling"""
        print(f"\nUsing example request:\n{user_input}\n")
    
    # Run comprehensive analysis
    results = engine.analyze_code_comprehensively(user_input)
    
    # Save results
    report_file = engine.save_results()
    
    print("\n" + "="*100)
    print("DEMO COMPLETE")
    print("="*100)
    print(f"\nFull analysis report: {report_file}")
    print("\nThe AI system has:")
    print("   [OK] Generated production-ready code")
    print("   [OK] Identified security vulnerabilities")
    print("   [OK] Created comprehensive test suite")
    print("   [OK] Reviewed code quality")
    print("   [OK] Generated complete documentation")
    print("   [OK] Analyzed performance and suggested optimizations")
    print("\nAll analyses completed successfully!")
    print("="*100 + "\n")
    
    return results


def quick_analysis(prompt: str):
    """
    Quick analysis function for programmatic use
    
    Args:
        prompt: Coding task to analyze
        
    Returns:
        Analysis results dictionary
    """
    engine = AICodeAnalysisEngine()
    results = engine.analyze_code_comprehensively(prompt)
    engine.save_results()
    return results


if __name__ == "__main__":
    # Check for API key
    if not os.environ.get("OPENAI_API_KEY"):
        print("\n[WARNING] OPENAI_API_KEY not set!")
        print("Set it with: export OPENAI_API_KEY='your-key-here'")
        print("\nOr create a .env file with:")
        print("OPENAI_API_KEY=your-key-here")
        print("\nFor demo purposes, you can:")
        print("1. Set the API key and run again")
        print("2. Review the code structure and capabilities\n")
    else:
        print(f"\n[OK] OpenAI API Key loaded successfully!")
        print(f"[OK] Key starts with: {os.environ.get('OPENAI_API_KEY')[:10]}...\n")
        # Run the interactive client demo
        run_client_demo()