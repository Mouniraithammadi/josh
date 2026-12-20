# Lake County Parcel Data Pipeline

Combine ArcGIS parcel records with property details from the Lake County Property Appraiser. The Python pipeline normalizes county fields and writes the combined records to MongoDB in batches.

## Follow one parcel

| Stage | Implementation | What to verify |
| --- | --- | --- |
| Source records | [fetch_api.py](fetch_api.py) | The configured ArcGIS layer returns the expected parcel identifiers. |
| Property lookup | [scrap.py](scrap.py) | The alternate key resolves to the same property on the county site. |
| Normalization | [db/columns.py](db/columns.py) | Source fields map to the intended output names and dates. |
| Persistence | [db/db.py](db/db.py) | The destination collection contains the expected merged record. |

The configured ArcGIS endpoint references `parcels_2022`. Check the source year before using the results as a current inventory.

## Local setup

```bash
git clone https://github.com/Mouniraithammadi/josh.git
cd josh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The original deployment used a US instance. Verify that you have authorized access to the configured sources. Review the connection setup in `db/db.py` and use a disposable MongoDB collection with private credentials.

The batch entry point is `python scrap.py`. Before a full run, limit the input to a small sample and check a parcel with missing fields as well as a complete record. Compare the normalized values with the county page and verify the number of documents written.

## Azure Functions

[azure_fucntion/](azure_fucntion/) contains a separate copy of the processing code, its own dependencies and a timer entry point. Review [function_app.py](azure_fucntion/function_app.py) before launching the host because a timer can run at startup. Keep local settings out of deployment artifacts and check both copies when changing field mappings.

---

**Topics** · [python](https://github.com/topics/python) · [arcgis](https://github.com/topics/arcgis) · [mongodb](https://github.com/topics/mongodb) · [azure-functions](https://github.com/topics/azure-functions) · [data-engineering](https://github.com/topics/data-engineering) · [etl](https://github.com/topics/etl)
