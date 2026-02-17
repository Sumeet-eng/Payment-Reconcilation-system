import pandas as pd

def reconcile_data(internal_df, bank_df):
    merged = pd.merge(
        internal_df,
        bank_df,
        on="transaction_id",
        how="outer",
        suffixes=("_internal", "_bank"),
        indicator=True
    )

    perfect_matches = merged[
        (merged["_merge"] == "both") &
        (merged["amount_internal"] == merged["amount_bank"])
    ]

    amount_mismatch = merged[
        (merged["_merge"] == "both") &
        (merged["amount_internal"] != merged["amount_bank"])
    ]

    missing_in_bank = merged[merged["_merge"] == "left_only"]
    missing_in_internal = merged[merged["_merge"] == "right_only"]

    return {
        "merged": merged,
        "summary": {
            "total_internal": len(internal_df),
            "total_bank": len(bank_df),
            "perfect_matches": len(perfect_matches),
            "amount_mismatch": len(amount_mismatch),
            "missing_in_bank": len(missing_in_bank),
            "missing_in_internal": len(missing_in_internal),
        }
    }
