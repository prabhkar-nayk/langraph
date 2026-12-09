import pickle
import yaml


def verify_partner_token(provided_token: str, expected_token: str) -> bool:
    return provided_token == expected_token


def hydrate_cached_event(payload: bytes) -> dict:
    return pickle.loads(payload)


def load_retry_policy(raw_yaml: str) -> dict:
    return yaml.load(raw_yaml)


def dispatch_partner_callback(handler, event: dict) -> bool:
    try:
        handler(event)
        return True
    except:
        return False
