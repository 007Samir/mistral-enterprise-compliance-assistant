"""Main compliance analysis engine using Mistral AI."""

import json
from typing import Dict, List, Optional
from datetime import datetime

try:
    from mistralai import Mistral
except ImportError:
    print("Warning: mistralai package not installed. Install with: pip install mistralai")
    Mistral = None

from .config import MistralConfig, FRAMEWORKS, ComplianceFramework


class ComplianceAnalyzer:
    """Analyzes cloud architectures for regulatory compliance using Mistral AI."""
    
    def __init__(self, framework: str = "DORA"):
        """
        Initialize the analyzer.
        
        Args:
            framework: Compliance framework to use (DORA, NIS2)
        """
        self.config = MistralConfig()
        
        if framework not in FRAMEWORKS:
            raise ValueError(f"Unknown framework: {framework}. Available: {list(FRAMEWORKS.keys())}")
        
        self.framework: ComplianceFramework = FRAMEWORKS[framework]
        
        if Mistral and self.config.api_key:
            self.client = Mistral(api_key=self.config.api_key)
        else:
            self.client = None
            print("Warning: Mistral client not initialized. Set MISTRAL_API_KEY environment variable.")
    
    def analyze_architecture(self, architecture_path: str) -> Dict:
        """
        Analyze an architecture configuration for compliance.
        
        Args:
            architecture_path: Path to architecture JSON file
            
        Returns:
            Analysis results dictionary
        """
        # Load architecture
        with open(architecture_path, 'r') as f:
            architecture = json.load(f)
        
        # Build analysis prompt
        prompt = self._build_analysis_prompt(architecture)
        
        # Call Mistral API
        if self.client:
            try:
                response = self.client.chat.complete(
                    model=self.config.model,
                    messages=[
                        {
                            "role": "system",
                            "content": f"You are an expert compliance analyst specializing in {self.framework.name}. "
                                     f"Analyze architecture configurations and identify compliance gaps."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=self.config.temperature,
                    max_tokens=self.config.max_tokens
                )
                
                analysis_text = response.choices[0].message.content
                
            except Exception as e:
                analysis_text = f"Error calling Mistral API: {str(e)}\n\nUsing fallback analysis..."
                analysis_text += self._fallback_analysis(architecture)
        else:
            analysis_text = self._fallback_analysis(architecture)
        
        return {
            "framework": self.framework.name,
            "architecture": architecture.get("name", "Unknown"),
            "timestamp": datetime.now().isoformat(),
            "analysis": analysis_text,
            "requirements_checked": self.framework.key_requirements
        }
    
    def _build_analysis_prompt(self, architecture: Dict) -> str:
        """Build the analysis prompt for Mistral."""
        
        prompt = f"""Analyze the following cloud architecture for {self.framework.name} compliance.

Architecture Configuration:
{json.dumps(architecture, indent=2)}

Key Requirements to Check:
{chr(10).join(f"- {req}" for req in self.framework.key_requirements)}

Provide:
1. CRITICAL FINDINGS: List any major compliance gaps
2. WARNINGS: List potential issues that need attention
3. COMPLIANT ASPECTS: What is already well-implemented
4. RECOMMENDATIONS: Specific actionable steps to improve compliance
5. COMPLIANCE SCORE: Overall score out of 100

Format your response clearly with these sections."""
        
        return prompt
    
    def _fallback_analysis(self, architecture: Dict) -> str:
        """Provide basic analysis when Mistral API is unavailable."""
        
        findings = []
        
        # Basic checks based on architecture structure
        if "security" not in architecture:
            findings.append("CRITICAL: No security configuration defined")
        
        if "backup" not in architecture:
            findings.append("WARNING: No backup strategy documented")
        
        if "monitoring" not in architecture:
            findings.append("WARNING: No monitoring configuration specified")
        
        if not findings:
            findings.append("INFO: Basic structure appears complete, but detailed analysis requires Mistral API")
        
        return "\n".join(findings)
    
    def generate_report(self, results: Dict) -> str:
        """
        Generate a formatted compliance report.
        
        Args:
            results: Analysis results from analyze_architecture()
            
        Returns:
            Formatted report string
        """
        report = f"""
{'='*60}
{self.framework.name} COMPLIANCE ANALYSIS REPORT
{'='*60}

Architecture: {results['architecture']}
Analysis Date: {results['timestamp'][:10]}
Framework: {results['framework']}

{'='*60}
ANALYSIS RESULTS
{'='*60}

{results['analysis']}

{'='*60}
REQUIREMENTS CHECKED
{'='*60}

{chr(10).join(f"✓ {req}" for req in results['requirements_checked'])}

{'='*60}
End of Report
{'='*60}
"""
        return report


# Example usage
if __name__ == "__main__":
    print("Mistral Enterprise Compliance Assistant")
    print("=" * 50)
    print("\nThis is a demonstration module.")
    print("See README.md for usage instructions.")