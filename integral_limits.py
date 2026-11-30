import ctypes
SHORT_MIN, SHORT_MAX = -32768, 32767
print("1) min and max:", SHORT_MIN, SHORT_MAX)
print("2) MAX - MIN =", SHORT_MAX - SHORT_MIN)
print("3) 40000 stored in a short ->", ctypes.c_int16(40000).value)