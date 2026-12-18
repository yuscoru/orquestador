"""Read-only local API profile for inspecting agent monitoring.

This launcher is intentionally separate from run_api_local_ui.py. It connects to the
configured DEV DocumentDB but blocks Mongo writes before importing the application.
It provides synthetic in-memory identities for the frontend's Bearer and x-api-key
flows, including agents.read_all, without creating or changing any DEV user/role.

Run only on loopback. Do not use this launcher for invoke/cancel/write operations.
"""

from __future__ import annotations

import os
import sys
import types

REPO = "/root/soarplus-api"
API_DIR = os.path.join(REPO, "api")

MONITOR_USER_ID = "local-monitor-admin"
MONITOR_BEARER = "local-monitor-admin"
MONITOR_API_KEY = "local-monitor-api-key"

LOCAL_IDENTITIES = {
    MONITOR_BEARER: (MONITOR_USER_ID, {"agents.read_all", "quality.view"}, True),
}
BY_USER_ID = {
    user_id: (capabilities, is_admin)
    for user_id, capabilities, is_admin in LOCAL_IDENTITIES.values()
}

API_PORT = int(os.environ.pop("PORT", None) or os.environ.get("API_PORT", 8000))
os.environ.pop("HOST", None)
API_HOST = "127.0.0.1"

os.environ.setdefault("DOCUMENTDB_USER", os.environ.get("API_DB_USER", ""))
os.environ.setdefault("DOCUMENTDB_PASS", os.environ.get("API_DB_PASS", ""))
os.environ.setdefault("DOCUMENTDB_ENDPOINT", os.environ.get("API_DB_HOST", ""))
os.environ.setdefault("AWS_REGION", os.environ.get("aws_region", "eu-west-1"))
os.environ.setdefault("AGENT_DISCOVERY_DB_FALLBACK", "1")
os.environ.setdefault("CORS_ORIGINS", "http://localhost:3000")

missing = [
    name
    for name in ("DOCUMENTDB_USER", "DOCUMENTDB_PASS", "DOCUMENTDB_ENDPOINT")
    if not os.environ.get(name)
]
if missing:
    raise SystemExit(f"ERROR: faltan variables obligatorias: {', '.join(missing)}")

os.chdir(API_DIR)
sys.path.insert(0, API_DIR)

# Install the Mongo write guard before DatabaseService or api.app is imported.
from pymongo.collection import Collection  # noqa: E402

_WRITE_METHODS = (
    "insert_one",
    "insert_many",
    "update_one",
    "update_many",
    "replace_one",
    "delete_one",
    "delete_many",
    "find_one_and_update",
    "find_one_and_replace",
    "find_one_and_delete",
    "bulk_write",
    "create_index",
    "create_indexes",
    "drop_index",
    "drop_indexes",
    "drop",
)


def _blocked(method_name):
    def guard(self, *args, **kwargs):
        print(f"[READONLY-MONITOR-GUARD] bloqueado {self.name}.{method_name}", flush=True)
        raise PermissionError(f"local monitoring read-only guard: {self.name}.{method_name} bloqueado")

    return guard


for _method in _WRITE_METHODS:
    setattr(Collection, _method, _blocked(_method))

from AWS.documentdb import DatabaseService  # noqa: E402


def _no_write_step(self, *args, **kwargs):
    return None


for _step in (
    "_ensure_indexes",
    "_fix_groups_as_string",
    "_safe_create_index",
    "ensure_manage_capability_ids_migrated",
    "ensure_predefined_roles_seeded",
    "ensure_baseline_roles_backfilled",
    "ensure_llm_config_override_agent_pin_capability_backfilled",
    "ensure_new_playbooks_domains_datasource_capabilities_backfilled",
    "ensure_quality_view_capability_backfilled",
):
    setattr(DatabaseService, _step, _no_write_step)

_backfill_stub = types.ModuleType("backfill_usage_metrics")
_backfill_stub.run_migration = lambda *args, **kwargs: print(
    "[READONLY-MONITOR-GUARD] backfill_usage_metrics omitido", flush=True
)
sys.modules["backfill_usage_metrics"] = _backfill_stub

_original_capabilities = DatabaseService.get_effective_capabilities
_original_attribute = DatabaseService.get_user_attribute
_original_user_info = DatabaseService.get_userinfo_by_attribute
_original_user_settings = DatabaseService.get_user_settings


def _capabilities(self, user_id):
    if user_id in BY_USER_ID:
        return sorted(BY_USER_ID[user_id][0])
    return _original_capabilities(self, user_id)


def _attribute(self, user_id, key):
    if user_id in BY_USER_ID and key == "is_admin":
        return BY_USER_ID[user_id][1]
    return _original_attribute(self, user_id, key)


def _user_info(self, attribute, value):
    if attribute == "user_id" and value in BY_USER_ID:
        capabilities, is_admin = BY_USER_ID[value]
        return {
            "user_id": value,
            "username": "local-monitor-admin",
            "email": "local-monitor-admin@local.invalid",
            "name": "Local Monitor Admin",
            "is_admin": is_admin,
            "tags": [],
            "bucket_name": None,
            "s3_access_key": None,
            "s3_secret_key": None,
            "llm_api_key": MONITOR_API_KEY,
        }
    # The synthetic transport key must never resolve a real DEV user.
    if attribute == "llm_api_key":
        if value == MONITOR_API_KEY:
            return _user_info(self, "user_id", MONITOR_USER_ID)
        return None
    return _original_user_info(self, attribute, value)


def _user_settings(self, user_id):
    if user_id in BY_USER_ID:
        return {"llm_api_key": MONITOR_API_KEY, "ia_language": None}
    return _original_user_settings(self, user_id)


DatabaseService.get_effective_capabilities = _capabilities
DatabaseService.get_user_attribute = _attribute
DatabaseService.get_userinfo_by_attribute = _user_info
DatabaseService.get_user_settings = _user_settings

from controllers.controller import AuthController  # noqa: E402

_original_validate = AuthController.validate_token


def _validate(self, token):
    if token in LOCAL_IDENTITIES:
        user_id = LOCAL_IDENTITIES[token][0]
        return {
            "sub": user_id,
            "username": user_id,
            "token_use": "access",
            "scope": "local-monitoring-read-only",
        }
    return _original_validate(self, token)


AuthController.validate_token = _validate

# Discovery is not needed for reading stored tasks and can mutate agent_registry/stale state.
from lib.agent_discovery import BackgroundDiscoveryService  # noqa: E402


def _discovery_disabled(self, *args, **kwargs):
    print("[READONLY-MONITOR-GUARD] agent discovery background omitido", flush=True)


BackgroundDiscoveryService.start = _discovery_disabled
BackgroundDiscoveryService.stop = lambda self, *args, **kwargs: None

import uvicorn  # noqa: E402
from api import app  # noqa: E402

print(
    f"[LOCAL-MONITORING] http://{API_HOST}:{API_PORT} read-only; "
    f"Bearer={MONITOR_BEARER}; x-api-key={MONITOR_API_KEY}",
    flush=True,
)
uvicorn.run(
    app,
    host=API_HOST,
    port=API_PORT,
    proxy_headers=True,
    log_level="info",
)
