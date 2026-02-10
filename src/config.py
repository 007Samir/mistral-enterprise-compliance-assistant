"""Configuration management for Mistral Compliance Assistant."""

import os
from typing import Optional
from pydantic import BaseModel, Field


class MistralConfig(BaseModel):
    """Mistral API configuration."""
    
    api_key: str = Field(default_factory=lambda: os.getenv("MISTRAL_API_KEY", ""))
    model: str = Field(default="mistral-large-latest")
    max_tokens: int = Field(default=2000)
    temperature: float = Field(default=0.3)  # Lower for more deterministic compliance analysis


class ComplianceFramework(BaseModel):
    """Compliance framework configuration."""
    
    name: str
    description: str
    key_requirements: list[str]
    
    
# Predefined frameworks
FRAMEWORKS = {
    "DORA": ComplianceFramework(
        name="Digital Operational Resilience Act",
        description="EU regulation for financial sector ICT risk management",
        key_requirements=[
            "ICT risk management framework",
            "Incident reporting mechanisms",
            "Digital operational resilience testing",
            "Third-party ICT risk management",
            "Information sharing arrangements"
        ]
    ),
    "NIS2": ComplianceFramework(
        name="Network and Information Security Directive 2",
        description="EU cybersecurity requirements for critical infrastructure",
        key_requirements=[
            "Risk management measures",
            "Incident handling and reporting",
            "Business continuity and crisis management",
            "Supply chain security",
            "Cybersecurity training and awareness"
        ]
    )
}