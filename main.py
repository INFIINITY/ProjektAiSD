import ctypes
import os
import sys
import numpy as np

# The library sits next to this script: library.dll on Windows, library.so elsewhere
nazwa_biblioteki = 'library.dll' if sys.platform == 'win32' else 'library.so'
biblioteka = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), nazwa_biblioteki))

biblioteka.policz_rozklad.argtypes = [ctypes.POINTER(ctypes.c_uint32), ctypes.c_uint32]
biblioteka.policz_rozklad.restype = ctypes.POINTER(ctypes.c_uint64)

biblioteka.usun_tablice.argtypes = [ctypes.POINTER(ctypes.c_uint64)]

k = 2
N = 1 << k
S_lista = [3, 1, 0, 2]

S_c_tablica = (ctypes.c_uint32 * N)(*S_lista)

wskaznik_wynik = biblioteka.policz_rozklad(S_c_tablica, ctypes.c_uint32(k))

if wskaznik_wynik:
    plaska_lista = [wskaznik_wynik[i] for i in range(N * N)]
    macierz_gotowa = np.array(plaska_lista).reshape((N, N))
    print(macierz_gotowa)
    
    biblioteka.usun_tablice(wskaznik_wynik)
