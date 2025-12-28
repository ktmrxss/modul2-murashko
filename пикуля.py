import pickle
from operator import itemgetter

with open('data.pickle', 'rb') as f:
    data = pickle.load(f)
endata = []
view_count = 0
for text in data[1:]:
    title, views, _ = text.split('/n')
    number = views.split(' ')[0]
    if 'тыс' in views:
        views = int(float(number.replace(',','.'))*1000)
    else:
        views = int(number)
        view_count += views
        endata.append([title, views])
file_data = '/n'.join(i[0])