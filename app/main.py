import pandas as pd

def get_gst_raf(csv_file, mac:str):
    """Function to read the flight gst, raf datasheet (csv file) and return the raf and gst values corresponding to the mac input of the flight."""
    df = pd.read_csv(csv_file)
    row = df[df['mac'] == mac]
    raf = row['raf'][0]
    gst_economy = row['gst_economy'][0]
    gst_premium_economy = row['gst_premium_economy'][0]
    gst_business = row['gst_business'][0]
    gst_first = row['gst_first'][0]

    data = {"raf":raf,"gst_economy":gst_economy,"gst_premium_economy":gst_premium_economy, "gst_business":gst_business,"gst_first":gst_first}

    return data

data = get_gst_raf(csv_file='aireline_settings.csv', mac="VS")
print(data)





