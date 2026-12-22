
import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_api_key_loading(monkeypatch):

    monkeypatch.setenv("GEMINI_API_KEY", "test-api-key")

    settings = Settings(_env_file=None)

    assert settings.GEMINI_API_KEY == "test-api-key"


def test_default_model(monkeypatch):

    monkeypatch.setenv("GEMINI_API_KEY", "test-api-key")
    monkeypatch.delenv("MODEL", raising=False)

    settings = Settings(_env_file=None)

    assert settings.MODEL == "gemini-3.5-flash-lite"


def test_custom_model(monkeypatch):

    monkeypatch.setenv("GEMINI_API_KEY", "test-api-key")
    monkeypatch.setenv("MODEL", "gemini-custom-model")

    settings = Settings(_env_file=None)

    assert settings.MODEL == "gemini-custom-model"


def test_missing_api_key(monkeypatch):

    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_environment_file_loading(tmp_path, monkeypatch):

    env_file = tmp_path / ".env"

    env_file.write_text(
        "GEMINI_API_KEY=test-env-key\n"
        "MODEL=gemini-env-model\n",
        encoding="utf-8"
    )

    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("MODEL", raising=False)

    settings = Settings(_env_file=env_file)

    assert settings.GEMINI_API_KEY == "test-env-key"
    assert settings.MODEL == "gemini-env-model"
