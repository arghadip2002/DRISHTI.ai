
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from app.services import report_service


def create_mock_pipeline():

    mock_prompt = MagicMock()
    mock_llm = MagicMock()
    mock_parser = MagicMock()

    mock_intermediate = MagicMock()
    mock_chain = MagicMock()

    mock_prompt.__or__.return_value = mock_intermediate
    mock_intermediate.__or__.return_value = mock_chain

    mock_chain.ainvoke = AsyncMock(return_value="# Generated Report")

    return mock_prompt, mock_llm, mock_parser, mock_chain


@pytest.mark.asyncio
async def test_successful_report_generation():

    mock_prompt, mock_llm, mock_parser, mock_chain = create_mock_pipeline()

    with patch.object(report_service, "report_prompt", mock_prompt), \
         patch.object(report_service, "llm", mock_llm), \
         patch.object(report_service, "StrOutputParser", return_value=mock_parser):

        result = await report_service.generate_report(
            report_type="brain_mri",
            data={"prediction": "glioma"}
        )

    assert result == "# Generated Report"


@pytest.mark.asyncio
async def test_json_serialization():

    mock_prompt, mock_llm, mock_parser, mock_chain = create_mock_pipeline()

    with patch.object(report_service, "report_prompt", mock_prompt), \
         patch.object(report_service, "llm", mock_llm), \
         patch.object(report_service, "StrOutputParser", return_value=mock_parser):

        await report_service.generate_report(
            report_type="brain_mri",
            data={"prediction": "glioma", "confidence": 0.96}
        )

    expected_data = """{
    "prediction": "glioma",
    "confidence": 0.96
}"""

    mock_chain.ainvoke.assert_awaited_once_with({
        "report_type": "brain_mri",
        "input_data": expected_data
    })


@pytest.mark.asyncio
async def test_different_report_types():

    mock_prompt, mock_llm, mock_parser, mock_chain = create_mock_pipeline()

    with patch.object(report_service, "report_prompt", mock_prompt), \
         patch.object(report_service, "llm", mock_llm), \
         patch.object(report_service, "StrOutputParser", return_value=mock_parser):

        await report_service.generate_report(
            report_type="general_medical",
            data={"result": "normal"}
        )

    call_args = mock_chain.ainvoke.call_args

    assert call_args.args[0]["report_type"] == "general_medical"


@pytest.mark.asyncio
async def test_llm_failure():

    mock_prompt, mock_llm, mock_parser, mock_chain = create_mock_pipeline()

    mock_chain.ainvoke.side_effect = RuntimeError("Gemini API failed")

    with patch.object(report_service, "report_prompt", mock_prompt), \
         patch.object(report_service, "llm", mock_llm), \
         patch.object(report_service, "StrOutputParser", return_value=mock_parser):

        with pytest.raises(RuntimeError, match="Gemini API failed"):

            await report_service.generate_report(
                report_type="brain_mri",
                data={"prediction": "glioma"}
            )


@pytest.mark.asyncio
async def test_empty_report_response():

    mock_prompt, mock_llm, mock_parser, mock_chain = create_mock_pipeline()

    mock_chain.ainvoke.return_value = ""

    with patch.object(report_service, "report_prompt", mock_prompt), \
         patch.object(report_service, "llm", mock_llm), \
         patch.object(report_service, "StrOutputParser", return_value=mock_parser):

        result = await report_service.generate_report(
            report_type="brain_mri",
            data={"prediction": "glioma"}
        )

    assert result == ""
