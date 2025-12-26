from db import test_connection, initialize_db, fetch_schema_metadata
from safety import classify_sql
from sql_generator import generate_sql_with_bedrock

def lambda_handler(event, context):
    
    # get nl query
    nl_query = event.get("query", "")
    print("[Handler] query: ", nl_query)
    
    # empty string
    if nl_query.strip() == "":
        return {
            "statusCode": 200,
            "body": {
                "nl_query": "",
                "sql": "",
                "is_safe": True,
                "risk_reasons": []
            }
        }
        

    # test database connection
    if not test_connection():
        return {"statusCode": 500, "body": "database connection failed"}

    # initialize database
    initialize_db()
    
    # retrieve schema details
    schema = fetch_schema_metadata()

    # generate sql 
    sql = generate_sql_with_bedrock(nl_query, schema)
    
    # safety check
    is_safe, reasons = classify_sql(sql)

    return {
        "statusCode": 200,
        "body": {
            "nl_query": nl_query,
            "sql": sql,
            "is_safe": is_safe,
            "risk_reasons": reasons
        }
    }
