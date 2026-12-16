import random

try:
    a=random.randfloat(1.0, 10.0)
except AttributeError as AE:
    print("Attribute has error in it")
