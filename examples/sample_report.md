# Sample Compliance Report

This is an example of what the Mistral Compliance Assistant generates.

## DORA Compliance Analysis

**Architecture**: Cloud Banking Platform  
**Analysis Date**: 2025-02-10

### CRITICAL FINDINGS

1. **Third-party ICT Risk**: AWS services contract lacks explicit DORA compliance verification
   - **Impact**: HIGH
   - **Requirement**: Article 28 - Third-party risk management
   - **Recommendation**: Update AWS contract with DORA-specific clauses or obtain compliance attestation

### WARNINGS

2. **Incident Reporting**: No automated incident classification system detected
   - **Impact**: MEDIUM
   - **Requirement**: Article 19 - Incident reporting
   - **Recommendation**: Implement automated incident severity classification

3. **Testing Documentation**: Digital resilience testing schedule not specified
   - **Impact**: MEDIUM  
   - **Requirement**: Article 26 - Testing of ICT tools
   - **Recommendation**: Establish quarterly resilience testing program

### COMPLIANT ASPECTS

✅ Multi-region disaster recovery (RTO: 4h, RPO: 1h)  
✅ Encryption at rest and in transit  
✅ Monitoring and alerting infrastructure  
✅ Automated backups with 30-day retention

### COMPLIANCE SCORE

**73/100** - Substantial compliance with areas needing attention

### PRIORITY ACTIONS

1. **IMMEDIATE** (0-30 days): Update vendor contracts
2. **SHORT-TERM** (30-90 days): Implement incident classification automation  
3. **MEDIUM-TERM** (90-180 days): Establish testing framework and documentation