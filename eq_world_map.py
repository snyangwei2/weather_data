from pathlib import Path
import json
import plotly.express as px
import pandas as pd

path = Path('eq_data/eq_data_30_day_m1.json')
try:
    contents = path.read_text()
except UnicodeDecodeError:
    contents = path.read_text(encoding='utf-8')
all_eq_data = json.loads(contents)


# path = Path('eq_data/readable_eq_data.json')
# readable_contents = json.dumps(all_eq_data, indent=4)
# path.write_text(readable_contents)

all_eq_dicts = all_eq_data['features']

mags, titles, lons, lats = [], [], [], []
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    title = eq_dict['properties']['title']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
    mags.append(mag)
    titles.append(title)
    lons.append(lon)
    lats.append(lat)

data = pd.DataFrame(data=zip(lons, lats, titles, mags), columns=['经度', '纬度', '位置', '震级'])
data.head()

fig = px.scatter(
  data,
  x='经度',
  y='纬度',
  labels={'x': 'Longitude', 'y': 'Latitude'},
  range_x=[-200, 200],
  range_y=[-90, 90],
  title='全球地震散点图',
  width=800,
  height=800,
  size='震级',
  size_max=10,
  color='震级',
  hover_name='位置',
)

fig.show()
