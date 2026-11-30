import time
import datetime

current_time = time.time()
print("Seconds since January 1, 1970:", current_time, " or 1.67e+09 in scientific notation")
x = datetime.datetime.now()
print(x.strftime("%B"), x.day, x.year)