#%%
import pandas as pd  #  type: ignore
from pathlib import Path

pd.set_option("display.notebook_repr_html", True)




#%%
# Carga del archivo desde un repo en GitHub (ruta independiente del directorio actual)
BASE_DIR = Path(__file__).resolve().parent
REPO_ROOT = BASE_DIR.parent
INPUT_FILE = REPO_ROOT / "files" / "input" / "truck_event_text_partition.csv"

truck_events = pd.read_csv(INPUT_FILE)

# Cabecera del archivo
truck_events.head()





#%%
# Obtención de un subconjunto de registros
# truck_events_subset = truck_events.head(10) 
truck_events_subset = truck_events[0:10]
truck_events_subset





#%%
# Obtención de un subconjunto de columnas
specific_columns = truck_events_subset[
    ["driverId", "eventTime", "eventType"]
]
specific_columns






#%%
# Obtención de un subconjunto de filas y columnas
new_sub_set = truck_events.loc[0:10, ["driverId", "eventTime", "eventType"]]
new_sub_set





#%%
# Obtención de un campo de un registro en particular
truck_events.iloc[1]





#%%
truck_events.iloc[1].eventKey


truck_events.iloc[1].eventKey



#%%
# Escritura de la tabla en el disco
OUTPUT_DIR = REPO_ROOT / "files" / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "specific-columns.csv"

specific_columns.to_csv(
    OUTPUT_FILE,
    sep=",",
    header=True,
    index=True,
)









