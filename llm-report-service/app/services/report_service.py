import json

from langchain_core.output_parsers import StrOutputParser

from app.services.llm_service import llm
from app.prompts.report_prompt import report_prompt


async def generate_report(report_type: str, data: dict) -> str:

    # Convert input dictionary into JSON string
    input_data = json.dumps(data, indent=4)

    # Create the LangChain pipeline
    chain = (
        report_prompt
        | llm
        | StrOutputParser()
    )

    # Execute the pipeline asynchronously
    report = await chain.ainvoke(
        {
            "report_type": report_type,
            "input_data": input_data
        }
    )

    return report