import pandas as pd

# Llegim els dos fitxers CSV

registrations_columns = ["Area", "ISO 3 code", "Area type", "Continent", "Date", "Data frequency", "Drivetrain", "Registrations"]

registrations = pd.read_csv('data/raw/dades_matriculacions_ember.csv', usecols=registrations_columns, parse_dates=['Date'])

pib_columns = ["Country Code", "2020", "2021", "2022", "2023", "2024", "2025"]

pib = pd.read_csv('data/raw/dades_PIB_banco_mundial.csv', usecols=pib_columns, skiprows=4)

# Transformació i filtratge de les dades de matriculacions

registrations["year"] = registrations["Date"].dt.year
registrations["month"] = registrations["Date"].dt.month

registrations = registrations[
    (registrations["Continent"] == "Europe") &
    (registrations["Area type"] == "Country or economy") &
    (registrations["Data frequency"] == "Monthly") &
    (registrations["year"].between(2020, 2025)) &
    (registrations["Drivetrain"].isin(["Battery electric", "All drivetrains"]))
]

registrations = registrations.rename(columns={
    "ISO 3 code": "country_code",
    "Area": "country"
})

registrations = registrations.pivot(
    index=["country", "country_code", "year", "month"],
    columns="Drivetrain",
    values="Registrations"
).dropna().reset_index()

# Seleccionem els anys amb els 12 mesos disponibles i calculem les matriculacions anuals de vehicles elèctrics i les totals

registrations = registrations.groupby(["country_code", "year"]).filter(lambda x: len(x) == 12)

registrations = registrations.groupby(["country", "country_code", "year"], as_index=False).agg(
    electric_registrations=("Battery electric", "sum"),
    total_registrations=("All drivetrains", "sum")
)

registrations["electric_percentage"] = registrations["electric_registrations"] / registrations["total_registrations"] * 100

# Transformació i filtratge de les dades del PIB per càpita

pib = pib.rename(columns={"Country Code": "country_code"})

pib = pib.melt(id_vars="country_code", var_name="year", value_name="pib")

pib["year"] = pib["year"].astype(int)

pib = pib.dropna()

# Unim els dos datasets pel codi de país i l'any

df = pd.merge(registrations, pib, on=["country_code", "year"])

# Seleccionem els països amb dades completes durant els sis anys

df = df.groupby("country_code").filter(lambda x: x["year"].nunique() == 6)

df = df.sort_values(["country", "year"])

# Guardem les dades processades

df.to_csv("data/processed_data.csv", index=False)