import json
import logging
from langchain_core.output_parsers import StrOutputParser
from app.services.llm_service import llm
from app.prompts.report_prompt import report_prompt

logger = logging.getLogger(__name__)

async def generate_report(report_type: str, data: dict) -> str:
    logger.info("REPORT GENERATION STARTED")
    # Convert input dictionary into JSON string
    input_data = json.dumps(data, indent=4)

    logger.info("LANGCHAIN chain is invoked")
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

    logger.info("REPORT GENERATION Completed")

    return report