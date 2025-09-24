import base64

# paste your base64 string here (copy from qr_payload in API response)
b64_data = """<iVBORw0KGgoAAAANSUhEUgAAAXIAAAFyAQAAAADAX2ykAAACd0lEQVR4nO2a0W3cMAxAH2sD9ykDGSCjyBt0pM7UDexRMkAA67OADPZDlHO+tEmDOs4JID/uLOl9ECBIkRRF+YjM3z6Eg/POO++88847/zdeTHqYRcT2hlUg1bPxRH2cP5iPqqq6AIRsRo5PF5WRTlVVdc9/tj7OH8T39p8GiD9BCEBUEEJGSSDQ5ZP0cf6T+bjU0Dy/ROUv1Mf5g/l0UdWni+oE6PTl+jj/P3yNz0GBBMxDB/OIEOude90CuTf9nf8nfhYRkQGLzz+WTiH1yMha0udz9XH+IF5u+pNCWADW/o+NS+9PNsnLmKz+1YlVmIdaE28Hp+rj/FE8pbrVZfsqy051Ctnyq6jZTqd709/5d8SaF2HX34gLFCNba8O+3L6t8Tuv1Vz3lq44cVm7/zbLm//GalpiceeMTnTm2FM9cPu2xlf7lgt3C9J0xeZm2gX33zb5Lb/qrpKsatrODL/dxG7fNnmRAWQMGRlZBdKlxuyQy8Gp+jh/FH9bFZW9qRq0Fknuv43yu/pou3CtIMolk/b8uV3+Kr+iZFULpSCyTBrcfxvmt/ejDITn8oygpAElPWQIz71EXWuf+t70d/4dua6PsK7kVf6859x/W+P3/at6E09BtcTn7cft2yRf4nN93e2ykvosICisPSVIpwefv2qaLx66gIzhl1jVC9g45aPXv43y2/0LlkRv70cv96/l1B6f2+P72404rUDQErMV1l7nx1y5e9Pf+bfllX2tNBogTmX0WYWwDdndm/7Ovy2385NK6rItWXsICzp/P00f54/la3+yiDWxrOscak86+vtRq/zt/OQ74vOTzjvvvPPOO38A/xt72/obgvE/SQAAAABJRU5ErkJggg==>"""

qr_bytes = base64.b64decode(b64_data)
with open("qr_code.png", "wb") as f:
    f.write(qr_bytes)

print("QR saved as qr_code.png")
