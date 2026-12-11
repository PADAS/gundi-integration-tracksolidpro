def test_type_description_defaults_to_the_portal_text():
    from app import settings

    assert settings.INTEGRATION_TYPE_DESCRIPTION == "Tracker positions every two minutes, with gap-filling track history."
