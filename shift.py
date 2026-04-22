#%%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import aioca

recorded_values = []

BPMx = [
    'BS-DI-EBPM-01:FT:X',
    'BS-DI-EBPM-02:FT:X',
    'BS-DI-EBPM-03:FT:X',
    'BS-DI-EBPM-04:FT:X',
    'BS-DI-EBPM-05:FT:X',
    'BS-DI-EBPM-06:FT:X',
    'BS-DI-EBPM-07:FT:X',
]
BPMy = [
    'BS-DI-EBPM-01:FT:Y',
    'BS-DI-EBPM-02:FT:Y',
    'BS-DI-EBPM-03:FT:Y',
    'BS-DI-EBPM-04:FT:Y',
    'BS-DI-EBPM-05:FT:Y',
    'BS-DI-EBPM-06:FT:Y',
    'BS-DI-EBPM-07:FT:Y',
]
BPMq = [
    'BS-DI-EBPM-01:FT:CHARGE',
    'BS-DI-EBPM-02:FT:CHARGE',
    'BS-DI-EBPM-03:FT:CHARGE',
    'BS-DI-EBPM-04:FT:CHARGE',
    'BS-DI-EBPM-05:FT:CHARGE',
    'BS-DI-EBPM-06:FT:CHARGE',
    'BS-DI-EBPM-07:FT:CHARGE',
]
transfer_efficiency = [
    'CS-DI-XFER-01:BR-SR-10',
]
dipoles = [
    'BS-PC-DIPOL-01:I',
    'BS-PC-DIPOL-02:I',
    'BS-PC-DIPOL-03:I',
]
quads = [
    'BS-PC-QUAD-01:I',
    'BS-PC-QUAD-02:I',
    'BS-PC-QUAD-03:I',
    'BS-PC-QUAD-04:I',
    'BS-PC-QUAD-05:I',
    'BS-PC-QUAD-06:I',
    'BS-PC-QUAD-07:I',
    'BS-PC-QUAD-08:I',
    'BS-PC-QUAD-09:I',
    'BS-PC-QUAD-10:I',
    'BS-PC-QUAD-11:I',
    'BS-PC-QUAD-12:I',
]
hstrs = [
    'BS-PC-HSTR-01:I',
    'BS-PC-HSTR-02:I',
    'BS-PC-HSTR-03:I',
    'BS-PC-HSTR-04:I',
    'BS-PC-HSTR-05:I',
    'BS-PC-HSTR-06:I',
    'BS-PC-HSTR-07:I',
]
vstrs = [
    'BS-PC-VSTR-01:I',
    'BS-PC-VSTR-02:I',
    'BS-PC-VSTR-03:I',
    'BS-PC-VSTR-04:I',
    'BS-PC-VSTR-05:I',
    'BS-PC-VSTR-06:I',
    'BS-PC-VSTR-07:I',
]

full_list_PV_names = [*hstrs, *vstrs, *quads, *BPMx, *BPMy, *BPMq]
# %%
while True:
