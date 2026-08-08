WPI_SCHEMA = {
    "required_columns": [
        "COMM_NAME",
        "COMM_CODE",
        "COMM_WT"
    ]
}

if dataset == "RBI" and "indicator_code" in transformed_filters:
    transformed_filters["sub_indicator_code"] = transformed_filters.pop("indicator_code")
