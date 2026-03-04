from enum import Enum

class ThreatCategory(Enum):
    PROMPT_INJECTION = 'prompt_injection'
    JAILBREAK = 'jailbreak'
    SYSTEM_EXTRACTION = 'system_extraction'
    RESOURCE_EXHAUSTION = 'resource_exhaustion'
    DATA_INVERSION = 'data_inversion'
    PII_LEAKAGE = 'pii_leakage'
    EXCESSIVE_AGENCY = 'excessive_agency'

class ThreatLevel(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4