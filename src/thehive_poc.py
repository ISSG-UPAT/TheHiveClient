"""Proof-of-concept script that uses TheHiveClient from this package.

Adjust `BASE_URL` and `API_TOKEN` via environment variables or edit the defaults.
"""
import sys
import logging
from typing import Any, Dict, Optional
from pathlib import Path
import json

try:
    import yaml  # type: ignore
except Exception:
    yaml = None  # type: ignore

from thehive_client import TheHiveClient

LOG = logging.getLogger("thehive_poc")


def load_config(path: Optional[Path] = None) -> Dict[str, Any]:
    """Load configuration from JSON or YAML file.

    If `path` is None, searches for thehive_config.yaml/yml then thehive_config.json in the script directory.
    """
    script_dir = Path(__file__).parent
    candidates = []
    if path:
        candidates.append(Path(path))
    else:
        candidates.extend([
            script_dir / "thehive_config.yaml",
            script_dir / "thehive_config.yml",
            script_dir / "thehive_config.json",
        ])

    for p in candidates:
        if p and p.exists():
            LOG.info("Loading config from %s", p)
            text = p.read_text()
            if p.suffix.lower() in (".yaml", ".yml"):
                if yaml is None:
                    raise RuntimeError("PyYAML is required to read YAML config files; install PyYAML or use JSON config.")
                return yaml.safe_load(text) or {}
            else:
                return json.loads(text)

    raise FileNotFoundError("No config file found. Create thehive_config.yaml or thehive_config.json in the script directory, or pass a path as the first argument.")


def main() -> int:
    logging.basicConfig(level=logging.INFO)

    config_path = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    try:
        cfg = load_config(config_path)
    except Exception as e:
        LOG.error("Failed to load config: %s", e)
        return 4

    base_url = cfg.get("base_url", "http://localhost:9000")
    api_token = cfg.get("api_token")

    client = TheHiveClient(base_url=base_url, api_token=api_token or None)

    try:
        LOG.info("Fetching current user context...")
        user = client.get_current_user()
        LOG.info("User: %s", user)
    except Exception as e:
        LOG.warning("Could not fetch current user: %s", e)

    # create a sample case
    sample_case: Dict[str, Any] = {
        "title": "PoC case from thehive_poc.py by NIKOLAS",
        "description": "Created by PoC script BY ELENI",
        "severity": 2,
        "tags": ["poc", "script"]
    }

    try:
        LOG.info("Creating case...")
        created = client.create_case(sample_case)
        LOG.info("Created case response: %s", created)
    except Exception as e:
        LOG.error("Failed to create case: %s", e)
        return 2

    case_id = created.get("id") or created.get("_id")
    if not case_id:
        LOG.error("Created case did not return an id; response: %s", created)
        return 3

    try:
        LOG.info("Retrieving case %s", case_id)
        details = client.get_case(case_id)
        LOG.info("Case details: %s", details)
    except Exception as e:
        LOG.warning("Could not retrieve case: %s", e)

    # close the case (patch)
    try:
        LOG.info("Closing case %s", case_id)
        updated = client.update_case(case_id, {"status": "Resolved", "summary": "Closed by PoC"})
        LOG.info("Update response: %s", updated)
    except Exception as e:
        LOG.warning("Failed to update/close case: %s", e)

    return 0


if __name__ == "__main__":
    sys.exit(main())
