from langchain_core.prompts import ChatPromptTemplate


report_prompt = ChatPromptTemplate.from_messages(

    [
        (
            "system",
            """
            You are a professional AI report generation assistant.

            Your task is to generate clear, accurate and professional
            reports based on the input data.

            Follow these rules:
            1. Analyze the provided data carefully.
            2. Use appropriate headings and sections.
            3. Explain technical findings clearly.
            4. Never invent missing information.
            5. Mention limitations where necessary.
            """
        ),

        (
            "human",
            """
            Generate a {report_type} report using the following data:

            {input_data}
            """
        )
    ]
)