
from unittest.mock import patch

import pytest

from app.services import llm_service


def test_llm_initialization():

    with patch.object(
        llm_service,
        "ChatGoogleGenerativeAI"
    ) as mock_llm:

        with patch.object(
            llm_service,
            "settings"
        ) as mock_settings:

            mock_settings.MODEL = "test-model"
            mock_settings.GEMINI_API_KEY = "test-api-key"

            result = llm_service.create_llm()

            mock_llm.assert_called_once_with(
                model="test-model",
                google_api_key="test-api-key",
                temperature=0.3
            )

            assert result is mock_llm.return_value


def test_llm_initialization_failure():

    with patch.object(
        llm_service,
        "ChatGoogleGenerativeAI",
        side_effect=RuntimeError("Gemini initialization failed")
    ):

        with pytest.raises(
            RuntimeError,
            match="Gemini initialization failed"
        ):

            llm_service.create_llm()
