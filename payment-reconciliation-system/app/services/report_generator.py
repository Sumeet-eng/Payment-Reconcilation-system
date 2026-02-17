import uuid
from datetime import datetime

def generate_report(summary):
    return {
        "reconciliation_id": str(uuid.uuid4()),
        "created_at": datetime.utcnow(),
        "summary": summary
    }
