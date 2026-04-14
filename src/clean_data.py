def clean_data(df):
    columns = ["title", "company_name", "location", "tags"]
    df = df[columns].copy()

    df.columns = ["job_title", "company", "location", "skills"]

    # Convert list → string
    df.loc[:, "skills"] = df["skills"].apply(
        lambda x: ", ".join(x) if isinstance(x, list) else x
    )

    df = df.dropna()
    df = df.drop_duplicates()

    return df
