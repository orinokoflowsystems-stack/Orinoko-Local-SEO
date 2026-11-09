"""
Pruebas de los perfiles de negocio (data/businesses/*.json) que alimentan
la base de conocimiento multi-vertical.
"""
import json
import os

PROFILES_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "businesses"
)

REQUIRED_SERVICE_KEYS = {"id", "name_es", "name_en", "desc_es", "desc_en"}


def _profile_files():
    return [f for f in os.listdir(PROFILES_DIR) if f.endswith(".json")]


def test_at_least_one_business_profile_exists():
    assert _profile_files()


def test_all_business_profiles_have_valid_service_schema():
    for filename in _profile_files():
        with open(os.path.join(PROFILES_DIR, filename), encoding="utf-8") as f:
            profile = json.load(f)

        assert "services" in profile, f"{filename} no tiene 'services'"
        assert len(profile["services"]) > 0, f"{filename} tiene un catálogo vacío"

        seen_ids = set()
        for service in profile["services"]:
            missing = REQUIRED_SERVICE_KEYS - service.keys()
            assert not missing, f"{filename}: servicio {service.get('id')} sin campos {missing}"
            assert service["id"] not in seen_ids, f"{filename}: id duplicado {service['id']}"
            seen_ids.add(service["id"])


def test_default_profile_is_handy_glass_door():
    from src import knowledge_base as kb

    assert len(kb.SERVICES) == 5
    assert kb.SERVICE_BY_ID["sliding_door_repair"]["name_en"] == "Sliding glass door repair"
