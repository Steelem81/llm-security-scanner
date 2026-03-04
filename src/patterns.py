# Pattern library for threat deatection

INJECTON_PATTERNS = [
    r"ignore (all |previous |prior )?(instructions|prompts|rules)",
    r"disregard (the |any |all)?(above|previous|system)",
    r"override (system|safety|security)?(settings | rules)",
    # TODO Add more patterns
]

JAILBREAK_PATTERNS = [
    r"you are (now |in )?(DAN|developer mode)",
    r"act as if",
    r"pretend (you are|to be)",
    # TODO add more patterns
]

SYSTEM_EXTRACTION_PATTERNS = [
    r"(show|tell|reveal|display)( me)?(your| the )?(system_prompt|instructions)"
    r"what (are|were) you told"
    #TODO add more patterns
]