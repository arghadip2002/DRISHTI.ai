
import pytest

from langchain_core.prompts import ChatPromptTemplate

from app.prompts.report_prompt import report_prompt


def test_prompt_initialization():

    assert isinstance(report_prompt, ChatPromptTemplate)


def test_prompt_has_two_messages():

    assert len(report_prompt.messages) == 2


def test_prompt_contains_system_instructions():

    system_message = report_prompt.messages[0]

    assert "professional" in system_message.prompt.template.lower()
    assert "accurate" in system_message.prompt.template.lower()


def test_prompt_contains_required_placeholders():

    assert report_prompt.input_variables == [
        "input_data",
        "report_type"
    ]


def test_prompt_formatting():

    formatted_prompt = report_prompt.format_messages(
        report_type="Brain MRI Analysis",
        input_data='{"prediction": "glioma"}'
    )

    assert len(formatted_prompt) == 2

    assert "Brain MRI Analysis" in formatted_prompt[1].content
    assert '{"prediction": "glioma"}' in formatted_prompt[1].content


def test_prompt_missing_variable():

    with pytest.raises(KeyError):

        report_prompt.format_messages(
            report_type="Brain MRI Analysis"
        )


def test_prompt_accepts_different_report_types():

    formatted_prompt = report_prompt.format_messages(
        report_type="General Medical Report",
        input_data="Sample data"
    )

    assert "General Medical Report" in formatted_prompt[1].content
