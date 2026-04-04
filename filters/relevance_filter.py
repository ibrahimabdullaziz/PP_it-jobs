"""
Relevance filter for IT Infrastructure & Operations job titles.

Two-layer filtering:
  1. Title-based whitelist / exclusion list (fast, always applied).
  2. Description keyword scoring (optional deep-check for ambiguous titles).
"""

import re
from typing import Optional
from loguru import logger

# ── Title Whitelist ────────────────────────────────────────────────────────────
# At least ONE of these patterns must appear in the title for a job to pass.
TITLE_WHITELIST = [
    r"system\s*admin",
    r"sysadmin",
    r"network\s*engineer",
    r"network\s*admin",
    r"devops",
    r"cloud\s*architect",
    r"cloud\s*engineer",
    r"data\s*center",
    r"infrastructure\s*engineer",
    r"infrastructure\s*manager",
    r"site\s*reliability",
    r"\bsre\b",
    r"\bit\s*ops\b",
    r"\bit\s*operations\b",
    r"\bit\s*support\b",
    r"\bit\s*admin",
    r"linux\s*admin",
    r"linux\s*engineer",
    r"windows\s*server",
    r"windows\s*admin",
    r"\bnoc\b",
    r"help\s*desk",
    r"platform\s*engineer",
    r"security\s*engineer",
    r"security\s*analyst",
    r"cyber\s*security",
    r"solutions\s*architect",
    r"technical\s*support",
    r"desktop\s*support",
    r"server\s*admin",
    r"virtualization",
    r"storage\s*engineer",
    r"backup\s*engineer",
    r"release\s*engineer",
    r"soc\s*analyst",
    r"incident\s*responder",
    r"penetration\s*tester",
    r"pentester",
    r"vulnerability\s*analyst",
    r"cloud\s*security",
    r"devsecops",
    r"infosec",
    r"compliance\s*officer",
    r"compliance\s*admin",
    r"security\s*specialist",
    r"information\s*security",
]

# Compiled for performance (case-insensitive)
_WHITELIST_RE = [re.compile(p, re.IGNORECASE) for p in TITLE_WHITELIST]

# ── Title Exclusion List ───────────────────────────────────────────────────────
# If ANY of these patterns match the title, the job is rejected immediately.
TITLE_EXCLUSIONS = [
    r"software\s*engineer",
    r"software\s*developer",
    r"\bfrontend\b",
    r"\bfront[\-\s]end\b",
    r"\bbackend\b",
    r"\bback[\-\s]end\b",
    r"\bfullstack\b",
    r"\bfull[\-\s]stack\b",
    r"web\s*developer",
    r"mobile\s*developer",
    r"ios\s*developer",
    r"android\s*developer",
    r"data\s*scientist",
    r"machine\s*learning",
    r"\bml\s*engineer",
    r"\bai\s*engineer",
    r"\bui[\s/]*ux\b",
    r"product\s*manager",
    r"product\s*designer",
    r"marketing",
    r"\bsales\b",
    r"recruiter",
    r"graphic\s*designer",
    r"content\s*writer",
    r"copywriter",
]

_EXCLUSION_RE = [re.compile(p, re.IGNORECASE) for p in TITLE_EXCLUSIONS]

# ── Description Keywords (for deep scoring) ────────────────────────────────────
DESCRIPTION_KEYWORDS = [
    "linux", "cisco", "aws", "azure", "gcp", "tcp/ip", "active directory",
    "vmware", "kubernetes", "docker", "terraform", "ansible", "jenkins",
    "nagios", "zabbix", "prometheus", "grafana", "firewall", "load balancer",
    "dns", "dhcp", "raid", "san", "nas", "powershell", "bash", "monitoring",
    "incident", "uptime", "datacenter", "data center", "on-call", "sla",
    "itil", "windows server", "hypervisor", "esxi", "openstack", "puppet",
    "chef", "pagerduty", "splunk", "elk", "siem", "dfir", "edr", "xdr", "ids/ips",
    "penetration test", "vulnerability management", "iso 27001", "nist", "soc2",
    "pci dss", "compliance",
]

# Minimum number of description keyword hits to accept an ambiguous title
DESCRIPTION_SCORE_THRESHOLD = 2


def is_relevant_it_ops_job(title: str, description: Optional[str] = None) -> bool:
    """
    Determines whether a job posting is relevant to IT Infrastructure & Operations.

    Args:
        title: The job title string.
        description: Optional full job description text for deep scoring.

    Returns:
        True if the job should be kept, False if it should be filtered out.
    """
    if not title:
        return False

    # ── Step 1: Exclusion check (highest priority) ─────────────────────────
    for pattern in _EXCLUSION_RE:
        if pattern.search(title):
            logger.debug(f"EXCLUDED by title pattern: '{title}'")
            return False

    # ── Step 2: Whitelist check ────────────────────────────────────────────
    for pattern in _WHITELIST_RE:
        if pattern.search(title):
            logger.debug(f"ACCEPTED by title whitelist: '{title}'")
            return True

    # ── Step 3: Description deep-scoring (ambiguous titles) ────────────────
    if description:
        description_lower = description.lower()
        score = sum(1 for kw in DESCRIPTION_KEYWORDS if kw in description_lower)
        if score >= DESCRIPTION_SCORE_THRESHOLD:
            logger.debug(
                f"ACCEPTED by description score ({score}): '{title}'"
            )
            return True
        else:
            logger.debug(
                f"REJECTED — low description score ({score}): '{title}'"
            )
            return False

    # ── Step 4: Title didn't match whitelist and no description available ──
    logger.debug(f"REJECTED — no whitelist match, no description: '{title}'")
    return False
