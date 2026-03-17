print("Left:")

x = 100

if x > 10:
    x = x + 10
elif x > 20:
    x = x + 50
else: x = x + 70

print(x)
# Prediction is that its gonna print 110 (100+10) because it's first matching condition branch in whole control flow

print("\nRight:")
x = 100
if x > 10:
    x = x + 10

if x > 20:
    x = x + 50

print(x)
# Prediction is that its gonna print 160 (100+10+50) because of matching conditions that logically separate and able to mutate 'x' sequentially

