"""A clearly FICTIONAL demo network. Nothing here is real."""
from .models import Network

DEMO_NETWORK = {
    "name": "Northwind Demo Corp (fictional)",
    "description": "Invented network for learning. Not a real organization.",
    "nodes": [
        {
            "id": "internet", "label": "Internet (modeled)", "type": "external",
            "is_entry_point": True,
            "description": "Modeled outside starting point.",
        },
        {
            "id": "web-portal", "label": "Customer Web Portal", "type": "service",
            "criticality": 3,
            "description": "Public website for fictional customers.",
            "weaknesses": [{
                "name": "Outdated web framework", "severity": 4,
                "description": "Modeled: the framework is several versions behind.",
                "mitigation": "Apply vendor updates and add a web application firewall.",
            }],
        },
        {
            "id": "vpn-gw", "label": "VPN Gateway", "type": "device",
            "criticality": 3,
            "description": "Remote access entry for staff.",
            "weaknesses": [{
                "name": "MFA not enforced", "severity": 3,
                "description": "Modeled: some accounts use a password only.",
                "mitigation": "Require multi-factor authentication for all accounts.",
            }],
        },
        {
            "id": "phish-user", "label": "Employee: Alex (fictional)", "type": "user",
            "criticality": 2,
            "description": "Regular staff member who receives external email.",
            "weaknesses": [{
                "name": "No phishing awareness training", "severity": 3,
                "description": "Modeled: no recent security training.",
                "mitigation": "Run regular phishing-awareness training and email filtering.",
            }],
        },
        {
            "id": "workstation-01", "label": "Workstation WS-01", "type": "device",
            "criticality": 2,
            "description": "Employee laptop on the office network.",
            "weaknesses": [{
                "name": "Missing OS patches", "severity": 3,
                "description": "Modeled: updates are delayed by weeks.",
                "mitigation": "Enable automatic patching and track patch compliance.",
            }],
        },
        {
            "id": "app-server", "label": "Application Server", "type": "device",
            "criticality": 4,
            "description": "Runs business logic behind the portal.",
            "weaknesses": [{
                "name": "Over-privileged service account", "severity": 4,
                "description": "Modeled: the app account has far more access than needed.",
                "mitigation": "Apply least privilege and restrict the account to required tables.",
            }],
        },
        {
            "id": "file-server", "label": "File Server", "type": "device",
            "criticality": 3,
            "description": "Shared documents for staff.",
            "weaknesses": [{
                "name": "Overly broad share permissions", "severity": 3,
                "description": "Modeled: many users can read most folders.",
                "mitigation": "Review share permissions and remove unneeded access.",
            }],
        },
        {
            "id": "admin-user", "label": "Admin: Sam (fictional)", "type": "user",
            "criticality": 4,
            "description": "Administrator with broad rights.",
            "weaknesses": [{
                "name": "Password reuse", "severity": 4,
                "description": "Modeled: the same password is used on several systems.",
                "mitigation": "Use a password manager, unique passwords, and separate admin accounts.",
            }],
        },
        {
            "id": "backup-server", "label": "Backup Server", "type": "device",
            "criticality": 4,
            "description": "Stores nightly copies of important data.",
            "weaknesses": [{
                "name": "Shared admin credentials", "severity": 4,
                "description": "Modeled: backups use one shared administrator login.",
                "mitigation": "Use individual accounts and keep backups isolated from the main network.",
            }],
        },
        {
            "id": "db-server", "label": "Customer Records Database", "type": "asset",
            "criticality": 5,
            "description": "CRITICAL ASSET: fictional customer records.",
            "weaknesses": [{
                "name": "Unencrypted backups", "severity": 3,
                "description": "Modeled: backup copies are stored without encryption.",
                "mitigation": "Encrypt backups and restrict who can restore them.",
            }],
        },
    ],
    "edges": [
        {"source": "internet", "target": "web-portal", "relationship": "reaches over HTTPS"},
        {"source": "internet", "target": "vpn-gw", "relationship": "connects to"},
        {"source": "internet", "target": "phish-user", "relationship": "sends email to"},
        {"source": "web-portal", "target": "app-server", "relationship": "calls"},
        {"source": "vpn-gw", "target": "workstation-01", "relationship": "grants network access to"},
        {"source": "phish-user", "target": "workstation-01", "relationship": "uses"},
        {"source": "workstation-01", "target": "file-server", "relationship": "can access"},
        {"source": "workstation-01", "target": "admin-user", "relationship": "admin signs in on"},
        {"source": "app-server", "target": "db-server", "relationship": "queries"},
        {"source": "admin-user", "target": "db-server", "relationship": "administers"},
        {"source": "file-server", "target": "backup-server", "relationship": "is backed up by"},
        {"source": "backup-server", "target": "db-server", "relationship": "holds copies of"},
    ],
}


def get_demo_network() -> Network:
    """Return the demo network, validated by the models."""
    return Network.model_validate(DEMO_NETWORK)