import math
import time

last = 1000

start = time.ticks_ms()
print("Prime numbers to", last)

print('2, 3, 5, 7', end='')
for number in range(11, last, 2):
    prime = True
    for divider in range(2, int(math.sqrt(number)) + 1):
        if number % divider == 0:
            prime = False
            break

    if prime:
        print(',', number, end='')

end = time.ticks_ms()
print('\nThis took:', time.ticks_diff(end, start), 'ms.')
