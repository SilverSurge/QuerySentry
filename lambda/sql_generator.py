import boto3
import json
import os

bedrock = boto3.client("bedrock-runtime", region_name=os.environ.get("AWS_REGION", "us-east-1"))

MODEL_ID = os.environ.get("BEDROCK_MODEL_ID", "amazon.titan-text-express-v1")

def generate_sql_with_bedrock(nl_query, schema):
    prompt = f"""
    You are an expert SQL assistant.

    Database schema:
    Tables: {schema['tables']}
    Foreign keys: {schema['foreign_keys']}

    User request:
    "{nl_query}"

    Rules:
    - Only SELECT queries
    - Use valid joins
    - Always include LIMIT
    - No explanation, SQL only
    """

    body = {
        "inputText": prompt,
        "textGenerationConfig": {
            "maxTokenCount": 512,
            "temperature": 0.1,
            "topP": 0.9
        }
    }

    response = bedrock.invoke_model(
        modelId=MODEL_ID,
        contentType="application/json",
        accept="application/json",
        body=json.dumps(body)
    )

    result = json.loads(response["body"].read())
    sql = result["results"][0]["outputText"].strip()

    return sql
