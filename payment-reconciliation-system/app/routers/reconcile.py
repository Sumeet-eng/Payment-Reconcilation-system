from fastapi import APIRouter, UploadFile, File
from app.services.file_parser import parse_csv
from app.services.matching_engine import reconcile_data
from app.services.report_generator import generate_report
from app.database import get_collection
from app.config import COLLECTION_NAME

router = APIRouter()

@router.post("/reconcile")
async def reconcile(
    internal_file: UploadFile = File(...),
    bank_file: UploadFile = File(...)
):
    internal_df = parse_csv(internal_file)
    bank_df = parse_csv(bank_file)

    result = reconcile_data(internal_df, bank_df)
    report = generate_report(result["summary"])

    collection = get_collection(COLLECTION_NAME)
    collection.insert_one(report)

    return report
