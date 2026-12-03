import time
import datetime

current_time = time.time()
txt = "or {time:.2e} in scientific notation"
print("Seconds since January 1, 1970:", current_time, txt.format(time=current_time))
x = datetime.datetime.fromtimestamp(current_time)
print(x.strftime("%b %d %Y"))
