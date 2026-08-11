#!/usr/bin/env python
import pandas as pd
import click
from sqlalchemy import create_engine


@click.command()
@click.option("--user", default="root", show_default=True, help="PostgreSQL username.")
@click.option("--password", default="root", show_default=True, help="PostgreSQL password.")
@click.option("--host", default="localhost", show_default=True, help="PostgreSQL host.")
@click.option("--port", default=5432, show_default=True, type=int, help="PostgreSQL port.")
@click.option("--database", default="ny_taxi", show_default=True, help="PostgreSQL database name.")
@click.option("--year", default=2021, show_default=True, type=int, help="Taxi data year.")
@click.option("--month", default=1, show_default=True, type=int, help="Taxi data month.")
def run(user, password, host, port, database, year, month):
    pg_user = user
    pg_pass = password
    pg_host = host
    pg_port = port
    pg_db = database

    engine = create_engine(
        f"postgresql+psycopg://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}"
    )

    print(f"Connecting to {pg_host}:{pg_port}/{pg_db} as {pg_user}")
    print(f"Using taxi data for year={year}, month={month}")

    prefix = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/"
    file_name = f"yellow_tripdata_{year:04d}-{month:02d}.csv.gz"

    df = pd.read_csv(prefix + file_name, nrows=5)
    print(df.head())

    # Uncomment to write the data to PostgreSQL when ready.
    # df.to_sql(name="yellow_taxi_data", con=engine, if_exists="replace", index=False)


if __name__ == "__main__":
    run()
#!/usr/bin/env python
import pandas as pd
import click
from sqlalchemy import create_engine


@click.command()
@click.option("--user", default="root", show_default=True, help="PostgreSQL username.")
@click.option("--password", default="root", show_default=True, help="PostgreSQL password.")
@click.option("--host", default="localhost", show_default=True, help="PostgreSQL host.")
@click.option("--port", default=5432, show_default=True, type=int, help="PostgreSQL port.")
@click.option("--database", default="ny_taxi", show_default=True, help="PostgreSQL database name.")
@click.option("--year", default=2021, show_default=True, type=int, help="Taxi data year.")
@click.option("--month", default=1, show_default=True, type=int, help="Taxi data month.")
def run(user, password, host, port, database, year, month):
    pg_user = user
    pg_pass = password
    pg_host = host
    pg_port = port
    pg_db = database

    engine = create_engine(
        f"postgresql+psycopg://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}"
    )

    print(f"Connecting to {pg_host}:{pg_port}/{pg_db} as {pg_user}")
    print(f"Using taxi data for year={year}, month={month}")

    prefix = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/"
    file_name = f"yellow_tripdata_{year:04d}-{month:02d}.csv.gz"

    df = pd.read_csv(prefix + file_name, nrows=5)
    print(df.head())

    # Uncomment to write the data to PostgreSQL when ready.
    # df.to_sql(name="yellow_taxi_data", con=engine, if_exists="replace", index=False)


if __name__ == "__main__":
    run()