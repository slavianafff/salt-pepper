from datetime import datetime, timedelta

def date_in_future(integer):
    if not isinstance(integer, int):
        return datetime.now().strftime('%d-%m-%Y %H:%M:%S')
    future = datetime.now() + timedelta(days=integer)
    return future.strftime('%d-%m-%Y %H:%M:%S')

print(date_in_future([]))
print(date_in_future(2))