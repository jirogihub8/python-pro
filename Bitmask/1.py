
a=0b00101
b=0b01111
#print(bin(a^b)) # Output: 0b1010
"""
11 ->0
00 ->0
10 ->1
xor

"""

a=0b00101
b=0b01111
#print(bin(a|b)) #0b1111
"""
10->1
11->1
01->1
or
"""

a=0b0111
b=0b1101
print(bin(a&b))
"""
11->1
and
"""
n=5
m=n<<5
print(m,bin(m))
print(n,bin(n))

