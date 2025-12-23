import json
import boto3
from datetime import datetime

s3 = boto3.client("s3")

BUCKET = "expense-tracker-ui-madhusudhanreddy2003"
KEY = "data/expenses.json"


def lambda_handler(event, context):
    method = event.get("httpMethod")

    # Load data ONCE
    expenses = load_expenses()

    # --------- CORS PREFLIGHT ---------
    if method == "OPTIONS":
        return {
            "statusCode": 200,
            "headers": cors(),
            "body": ""
        }

    # --------- READ (GET) ---------
    if method == "GET":
        return {
            "statusCode": 200,
            "headers": cors(),
            "body": json.dumps(expenses)
        }

    # --------- CREATE (POST) ---------
    if method == "POST":
        body = json.loads(event.get("body", "{}"))

        expense = {
            "date": body.get("date"),
            "category": body.get("category"),
            "amount": body.get("amount"),
            "timestamp": datetime.utcnow().isoformat()
        }

        expenses.append(expense)
        save_expenses(expenses)
        return success("Expense added successfully")

    # --------- DELETE ---------
    if method == "DELETE":
        body = json.loads(event.get("body", "{}"))
        timestamp = body.get("timestamp")

        if not timestamp:
            return error("Timestamp required")

        original_len = len(expenses)
        expenses = [e for e in expenses if e["timestamp"] != timestamp]

        if len(expenses) == original_len:
            return error("Expense not found")

        save_expenses(expenses)
        return success("Expense deleted successfully")

    # --------- UPDATE (PUT) ---------
    if method == "PUT":
        body = json.loads(event.get("body", "{}"))
        timestamp = body.get("timestamp")

        if not timestamp:
            return error("Timestamp required")

        found = False
        for e in expenses:
            if e["timestamp"] == timestamp:
                e["date"] = body.get("date", e["date"])
                e["category"] = body.get("category", e["category"])
                e["amount"] = body.get("amount", e["amount"])
                found = True
                break

        if not found:
            return error("Expense not found")

        save_expenses(expenses)
        return success("Expense updated successfully")

    return error("Unsupported HTTP method")


# ---------------- HELPERS ----------------

def load_expenses():
    try:
        obj = s3.get_object(Bucket=BUCKET, Key=KEY)
        return json.loads(obj["Body"].read())
    except Exception:
        return []


def save_expenses(expenses):
    s3.put_object(
        Bucket=BUCKET,
        Key=KEY,
        Body=json.dumps(expenses, indent=2),
        ContentType="application/json"
    )


def success(message):
    return {
        "statusCode": 200,
        "headers": cors(),
        "body": json.dumps({"message": message})
    }


def error(message):
    return {
        "statusCode": 400,
        "headers": cors(),
        "body": json.dumps({"error": message})
    }


def cors():
    return {
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Headers": "Content-Type",
        "Access-Control-Allow-Methods": "GET,POST,PUT,DELETE,OPTIONS"
    }
