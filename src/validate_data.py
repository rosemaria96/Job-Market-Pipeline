import os

def validate_data(df):
    os.makedirs("logs", exist_ok=True)

    issues = []

    if df.isnull().sum().sum() > 0:
        issues.append("Missing values found")

    if df.duplicated().sum() > 0:
        issues.append("Duplicate rows found")

    if len(df) == 0:
        issues.append("Dataset is empty")

    with open("logs/data_quality.log", "w") as f:
        if issues:
            for issue in issues:
                f.write(issue + "\n")
        else:
            f.write("No issues found")

    print("Validation complete!")
